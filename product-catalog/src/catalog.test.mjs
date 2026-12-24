import {test} from 'node:test';import assert from 'node:assert/strict';import {products,filterProducts,cartTotal,changeQuantity} from './catalog.mjs';
test('busca e categoria',()=>assert.deepEqual(filterProducts(products,'switch','Redes').map(p=>p.id),[2]));
test('orçamento e limite da quantidade',()=>{let c=changeQuantity({},2,12);assert.equal(c[2],9);assert.equal(cartTotal(c,products),9*22900);assert.deepEqual(changeQuantity(c,2,-9),{});});
