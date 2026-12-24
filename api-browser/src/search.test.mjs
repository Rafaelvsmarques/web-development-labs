import {test} from 'node:test';import assert from 'node:assert/strict';import {search,validate} from './search.mjs';const rows=[{id:1,name:'Rede',department:'Infraestrutura',channel:'Local'}];
test('validação e pesquisa',()=>{assert.deepEqual(search(validate(rows),' INFRA '),rows);assert.deepEqual(search(rows,'outro'),[]);assert.throws(()=>validate([{id:1}]));});
