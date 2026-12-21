import { appDeployments } from './deployment-config.js';
/** Publicly visible demonstrations. All local demos are safe, synthetic-data frontends.
 * The optional liveUrl can link to an actual separately-deployed application.
 * Keep liveUrl: null until a deployed service is tested and approved for publication.
 */
export const liveApps = [
  {id:'drone-operations',title:'Drone Operations',tag:'OPERATIONS · LARAVEL',short:'Manage sample assets, spare parts, requests, and approvals.',source:'https://github.com/R3tarb0y/Drone-Operation',path:'/apps/drone-operations/',project:'drone-operations',kind:'interactive-preview',liveUrl:appDeployments['drone-operations'],accent:'#86d5ff',mark:'◈'},
  {id:'product-api-explorer',title:'Product API Explorer',tag:'FRONTEND · REST API',short:'Browse, search, sort, and filter live public API product data.',source:'https://github.com/R3tarb0y/Tugas-API',path:'/apps/product-api-explorer/',project:'product-api-explorer',kind:'interactive-preview',liveUrl:appDeployments['product-api-explorer'],accent:'#a0c9ff',mark:'◇'},
  {id:'tic-tac-toe',title:'Tic-Tac-Toe',tag:'JAVASCRIPT · MINI GAME',short:'Play a complete browser game against a simple AI opponent.',source:'https://github.com/R3tarb0y/Tugas-Ticktactoe',path:'/apps/tic-tac-toe/',project:null,kind:'interactive-recreation',liveUrl:appDeployments['tic-tac-toe'],accent:'#bdadff',mark:'×'},
  {id:'rock-paper-scissors',title:'Rock Paper Scissors',tag:'JAVASCRIPT · MINI GAME',short:'Play rounds and see results update immediately.',source:'https://github.com/R3tarb0y/Tugas-game-gunting-kertas-batu',path:'/apps/rock-paper-scissors/',project:null,kind:'interactive-recreation',liveUrl:appDeployments['rock-paper-scissors'],accent:'#ffb8ce',mark:'✳'}
];
export const getApp = id => liveApps.find(app => app.id === id);