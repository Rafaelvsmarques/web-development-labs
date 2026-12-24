import {mkdir,copyFile} from 'node:fs/promises';
await mkdir('orders/static/orders',{recursive:true});
await copyFile('node_modules/bootstrap/dist/css/bootstrap.min.css','orders/static/orders/bootstrap.min.css');
