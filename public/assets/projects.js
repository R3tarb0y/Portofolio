/** Single source of truth. Names shown here do not rename the GitHub repositories. */
export const projects = [
  {
    slug: 'visionseg-lab', playground: 'segmentation', name: 'VisionSeg Lab', short: 'Exploring YOLO instance segmentation and TensorFlow U-Net semantic segmentation.',
    kicker: 'COMPUTER VISION · RESEARCH', type: 'ai', theme: 'cyan', number: '01', symbol: '◎',
    tagline: 'Giving pixels a purpose.',
    intro: 'A reproducible segmentation research workflow spanning dataset validation, model training, hyperparameter tuning, inference, and evaluation.',
    problem: 'Image segmentation experiments need consistent data preparation, fair evaluation, and repeatable training to produce useful findings.',
    solution: 'Built separate YOLO and U-Net pipelines, used Optuna to tune the YOLO configuration, and consolidated training artifacts for comparison.',
    features: ['Polygon-label validation and train/validation/test split', 'YOLO segmentation training and hyperparameter search', 'TensorFlow U-Net semantic-segmentation baseline', 'Inference overlays, evaluation metrics, and experiment reports'],
    stack: ['Python', 'YOLO', 'TensorFlow', 'Optuna', 'Computer Vision'],
    note: 'Repository documents a 90-image dataset and split of 63 training / 18 validation / 9 test images. Because YOLO and U-Net solve different segmentation tasks, their metrics are not presented as a directly equivalent leaderboard.',
    github: 'https://github.com/R3tarb0y/DeepLearning', demo: null,
    highlights: [{value:'90',label:'DOCUMENTED IMAGES'},{value:'2',label:'SEGMENTATION APPROACHES'},{value:'10',label:'OPTUNA TRIALS'}]
  },
  {
    slug: 'semantic-search', playground: 'search', name: 'Semantic Quran Search', short: 'A text-retrieval pipeline exploring TF-IDF, IndoBERT and translation.',
    kicker: 'NATURAL LANGUAGE PROCESSING', type: 'ai', theme: 'violet', number: '02', symbol: '✳',
    tagline: 'Searching beyond keywords.',
    intro: 'An exploratory search workflow for Quran text, translation, and tafsir, with classical and neural retrieval approaches.',
    problem: 'Keyword matching alone may miss relevant passages when users phrase questions differently from the indexed text.',
    solution: 'Implemented configurable corpus preparation, retrieval with TF-IDF and IndoBERT, and an experimental translation workflow.',
    features: ['Configurable document-processing pipeline', 'TF-IDF retrieval and reranking workflow', 'IndoBERT-based semantic retrieval', 'Exportable search results and evaluation configuration'],
    stack: ['Python', 'NLP', 'TF-IDF', 'IndoBERT', 'PyTorch'],
    note: 'This is a research/assignment implementation. Do not interpret retrieved passages as an authoritative religious ruling.',
    github: 'https://github.com/R3tarb0y/DL-Assignment-2', demo: null,
    highlights: [{value:'02',label:'RETRIEVAL METHODS'},{value:'NLP',label:'RESEARCH AREA'},{value:'GPU',label:'CONFIGURED TRAINING'}]
  },
  {
    slug: 'drone-operations', name: 'Drone Operations', short: 'A Laravel-based operations system for assets, spare parts, approval workflows, and budgets.',
    kicker: 'ENTERPRISE SOFTWARE', type: 'systems', theme: 'orange', number: '03', symbol: '⌘',
    tagline: 'Operations, organized.',
    intro: 'A web application bringing operational workflows into one connected environment, with inventory, requests, transfer records and reports.',
    problem: 'Operational processes become hard to follow when asset records, stock movements, and approval decisions live in disconnected places.',
    solution: 'Structured a Laravel application around operational modules for asset and spare-part tracking, receiving, requests, budgets, and reporting.',
    features: ['Asset records and asset-history routes', 'Spare-part stock in/out transactions', 'Request, receiving and transfer approval flows', 'Budget, estimation, realization and CSV reporting routes'],
    stack: ['Laravel', 'PHP', 'Database', 'Blade', 'Operations'],
    note: 'Feature descriptions are based on public route/controller structure. Production status and organizational impact have not been independently verified.',
    github: 'https://github.com/R3tarb0y/Drone-Operation', demo: null,
    highlights: [{value:'04+',label:'CORE WORKFLOWS'},{value:'PHP',label:'APPLICATION STACK'},{value:'WEB',label:'DELIVERY'}]
  },
  {
    slug: 'procurement-platform', name: 'Procurement & Inventory', short: 'A procurement, purchase order, and inventory management application built with Laravel.',
    kicker: 'BUSINESS APPLICATIONS', type: 'systems', theme: 'emerald', number: '04', symbol: '▦',
    tagline: 'Clarity across the supply flow.',
    intro: 'A business-oriented web platform for managing purchase orders, inventory records, and goods entering or leaving stock.',
    problem: 'Procurement and stock processes require consistent records to reduce manual tracking and connect related transactions.',
    solution: 'Organized purchasing and stock-management workflows through Laravel controllers, CRUD resources, and operational pages.',
    features: ['Purchase order management routes', 'Product and category records', 'Incoming and outgoing goods tracking', 'Inventory views and printable barcode route'],
    stack: ['Laravel', 'PHP', 'MySQL', 'Inventory Systems'],
    note: 'The name is a portfolio presentation title. It does not change the original OC-Jaya repository.',
    github: 'https://github.com/R3tarb0y/OC-Jaya', demo: null,
    highlights: [{value:'PO',label:'PROCUREMENT'},{value:'CRUD',label:'RECORD MANAGEMENT'},{value:'STOCK',label:'MOVEMENT TRACKING'}]
  },
  {
    slug: 'lubricant-inventory', name: 'Lubricant Inventory', short: 'Inventory and oil-management workflows with reporting and barcode handling.',
    kicker: 'INDUSTRIAL SOFTWARE', type: 'systems', theme: 'amber', number: '05', symbol: '◈',
    tagline: 'Better control of physical assets.',
    intro: 'A Laravel-based oil and inventory application with operational reporting and asset-facing workflows.',
    problem: 'Physical stock and inspection-related records are difficult to maintain without searchable inventory and clear export paths.',
    solution: 'Implemented structured oil and inventory controllers with CRUD operations, CSV/PDF export routes, and barcode-related functionality.',
    features: ['Oil records and management pages', 'Inventory CRUD', 'CSV and PDF export routes', 'Barcode printing routes'],
    stack: ['Laravel', 'PHP', 'Inventory', 'Reporting'],
    note: 'This repository shares concepts with oil-clinic. For the final portfolio, confirm whether the projects are separate products or iterations.',
    github: 'https://github.com/R3tarb0y/pertamina-lube-app', demo: null,
    highlights: [{value:'PDF',label:'REPORT OUTPUT'},{value:'CSV',label:'DATA EXPORT'},{value:'WEB',label:'APPLICATION'}]
  },
  {
    slug: 'food-classifier', playground: 'food', name: 'Indonesian Food Classifier', short: 'A computer vision study using a Keras classification model and training logs.',
    kicker: 'MACHINE LEARNING · EXPERIMENT', type: 'ai', theme: 'rose', number: '06', symbol: '✧',
    tagline: 'Learning patterns through images.',
    intro: 'An image-classification experiment exploring Indonesian food recognition with Keras and a notebook-driven research process.',
    problem: 'Visual classification models require documented datasets, training behavior, and evaluation before they are useful outside a notebook.',
    solution: 'Documented a notebook experiment with a serialized Keras model and recorded training logs, including a VGG-related log.',
    features: ['Notebook-based model exploration', 'Saved Keras model artifact', 'Training logs for analysis', 'Research reproducibility groundwork'],
    stack: ['Python', 'Keras', 'CNN', 'Jupyter'],
    note: 'The repository includes a Keras model and training logs. No accuracy claim is made here until metrics and dataset provenance are verified.',
    github: 'https://github.com/R3tarb0y/Forum-week-4', demo: null,
    highlights: [{value:'CNN',label:'MODEL FAMILY'},{value:'KERAS',label:'SAVED MODEL'},{value:'R&D',label:'PROJECT TYPE'}]
  },
  {
    slug: 'basketball-prediction', playground: 'basketball', name: 'Basketball Prediction Research', short: 'A notebook-based exploration of IBL basketball prediction data.',
    kicker: 'DATA SCIENCE · EXPLORATION', type: 'explorations', theme: 'indigo', number: '07', symbol: '◉',
    tagline: 'Finding signals in sports data.',
    intro: 'A data science notebook project focused on prediction-oriented analysis for Indonesian basketball.',
    problem: 'Sports results contain many variables, and useful prediction requires careful data preparation and evaluation.',
    solution: 'Explored a local basketball dataset in Python notebooks, creating a foundation for repeatable prediction experiments.',
    features: ['Jupyter notebook experiments', 'Tabular basketball dataset', 'Prediction-focused analysis', 'Opportunity for stronger holdout evaluation'],
    stack: ['Python', 'Jupyter', 'Data Science', 'Sports Analytics'],
    note: 'Exact model family and evaluation metrics have not been verified from the notebooks, so this page deliberately avoids performance claims.',
    github: 'https://github.com/R3tarb0y/Prediksi-IBL', demo: null,
    highlights: [{value:'IBL',label:'DATA DOMAIN'},{value:'PY',label:'WORKFLOW'},{value:'R&D',label:'PROJECT TYPE'}]
  },
  {
    slug: 'product-api-explorer', name: 'Product API Explorer', short: 'A simple frontend exercise rendering product information from a public REST API.',
    kicker: 'FRONTEND · EXPLORATION', type: 'explorations', theme: 'blue', number: '08', symbol: '◇',
    tagline: 'Small experiments. Strong foundations.',
    intro: 'A focused frontend exercise in fetching and rendering external product records using vanilla JavaScript.',
    problem: 'A useful web interface needs to transform JSON data into understandable content.',
    solution: 'Connected a browser page to Fake Store API and transformed returned product records into a tabular layout.',
    features: ['Fetch-based REST API integration', 'Client-side JSON rendering', 'Product table view', 'Vanilla HTML/CSS/JavaScript'],
    stack: ['HTML', 'CSS', 'JavaScript', 'REST API'],
    note: 'An early learning project, included as part of the technical journey rather than presented as a production commerce application.',
    github: 'https://github.com/R3tarb0y/Tugas-API', demo: null,
    highlights: [{value:'REST',label:'API INTEGRATION'},{value:'JS',label:'LANGUAGE'},{value:'WEB',label:'EXPERIMENT'}]
  }
];
export const findProject = slug => projects.find(p => p.slug === slug);
export const projectUrl = project => `/projects/${project.slug}/`;
