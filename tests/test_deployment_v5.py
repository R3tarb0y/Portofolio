"""Deployment architecture invariants; no cloud credentials required."""
import importlib.util
import json
import os
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]

def load_module(path: Path, name: str):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

class DeploymentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.worker = load_module(ROOT/'backend/app.py','cosmic_worker_v5')
        cls.gateway = load_module(ROOT/'gateway/app.py','cosmic_gateway_v5')

    def test_worker_rejects_missing_credentials(self):
        with patch.dict(os.environ, {'MODEL_API_KEY':''}):
            client=TestClient(self.worker.app)
            self.assertEqual(client.get('/ping').status_code,200)
            self.assertEqual(client.get('/health').status_code,503)
            self.assertEqual(client.post('/api/search',json={'query':'sample test'}).status_code,503)
        with patch.dict(os.environ, {'MODEL_API_KEY':'really-secret-private'}):
            client=TestClient(self.worker.app)
            self.assertEqual(client.get('/health').status_code,401)
            self.assertEqual(client.get('/health',headers={'X-Portfolio-Model-Key':'really-secret-private'}).status_code,200)
            self.assertEqual(client.post('/api/search',json={'query':'sample test'},headers={'X-Portfolio-Model-Key':'really-secret-private'}).status_code,503)

    def test_gateway_closed_without_private_model_config(self):
        with patch.dict(os.environ, {'MODEL_API_KEY':'','SEARCH_MODEL_URL':''}):
            client=TestClient(self.gateway.app)
            self.assertEqual(client.get('/ping').status_code,200)
            self.assertEqual(client.get('/health').json()['available'],[])
            self.assertEqual(client.post('/api/search',json={'query':'demo test'}).status_code,503)

    def test_gateway_does_not_accept_arbitrary_hosts(self):
        with patch.dict(os.environ, {'SEARCH_MODEL_URL':'http://169.254.169.254'}):
            self.assertIsNone(self.gateway.get_service_url('search'))
        with patch.dict(os.environ, {'SEARCH_MODEL_URL':'http://127.0.0.1:8000'}):
            self.assertEqual(self.gateway.get_service_url('search'),'http://127.0.0.1:8000')
        with patch.dict(os.environ, {'SEARCH_MODEL_URL':'https://secure-worker.example'}):
            self.assertEqual(self.gateway.get_service_url('search'),'https://secure-worker.example')

    def test_public_config_has_no_fake_deployments_or_secrets(self):
        text=(ROOT/'public/assets/deployment-config.js').read_text()
        self.assertEqual(text.count(': null'),6)
        self.assertNotIn('sk-',text)
        self.assertIn('appDeployments',text)
        self.assertIn('modelGatewayUrl = null',text)
        self.assertIn("deployment-config.js",(ROOT/'public/assets/live-apps.js').read_text())
        self.assertIn("deployment-config.js",(ROOT/'public/assets/playground.js').read_text())

    def test_deploy_files(self):
        for filename in ['backend/Dockerfile','backend/Dockerfile.gpu','gateway/Dockerfile',
                         'deploy/laravel/Dockerfile','deploy/laravel/railway.toml',
                         'deploy/laravel/.dockerignore']:
            self.assertTrue((ROOT/filename).exists(),filename)
        self.assertEqual(json.loads((ROOT/'vercel.json').read_text())['outputDirectory'],'public')

if __name__ == '__main__': unittest.main()
