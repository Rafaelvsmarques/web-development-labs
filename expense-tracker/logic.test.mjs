import {test} from 'node:test'; import assert from 'node:assert/strict';import {expense,summarize} from './logic.mjs';
test('centavos e filtro',()=>{let items=[expense('A',1.01,'Outros','a'),expense('B',2.05,'Transporte','b')];assert.equal(summarize(items).total,306);assert.equal(summarize(items,'Outros').total,101);});
test('rejeita entradas inválidas',()=>{for(const n of [-1,0,'NaN',Infinity])assert.throws(()=>expense('A',n,'Outros','a'));assert.throws(()=>expense(' ',1,'Outros','a'));});
