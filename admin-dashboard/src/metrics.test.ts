import {test} from 'node:test';import assert from 'node:assert/strict';import {filterArea,metrics} from './metrics.ts';import type {Request} from './metrics.ts';
const rows:Request[]=[{id:1,subject:'A',area:'Redes',status:'aberto',hours:0},{id:2,subject:'B',area:'Suporte',status:'resolvido',hours:5}];
test('separa abertas, resolvidas e filtro',()=>{assert.deepEqual(metrics(rows),{total:2,open:1,resolved:1,average:5});assert.equal(metrics(filterArea(rows,'Redes')).average,0);});
