import {expense,summarize} from './logic.mjs';
const key='expense-lab-v1';
let items=[];
try { const value=JSON.parse(localStorage.getItem(key)||'[]'); if(Array.isArray(value)) items=value.filter(x=>typeof x?.description==='string'&&Number.isSafeInteger(x.cents)&&x.cents>0&&typeof x.id==='string'); } catch {}
const byId=id=>document.getElementById(id);
const format=cents=>new Intl.NumberFormat('pt-BR',{style:'currency',currency:'BRL'}).format(cents/100);
function save(){try{localStorage.setItem(key,JSON.stringify(items));}catch{byId('message').textContent='Não foi possível persistir neste navegador.';}}
function render(){const {visible,total}=summarize(items,byId('filter').value);byId('total').textContent=format(total);byId('items').replaceChildren();for(const item of visible){const li=document.createElement('li');const label=document.createElement('span');label.textContent=item.description+' · '+item.category+' · '+format(item.cents);const remove=document.createElement('button');remove.textContent='Excluir';remove.addEventListener('click',()=>{items=items.filter(x=>x.id!==item.id);save();render();});li.append(label,remove);byId('items').append(li);}}
byId('form').addEventListener('submit',e=>{e.preventDefault();const data=new FormData(e.target);try{items.push(expense(data.get('description'),data.get('amount'),data.get('category'),crypto.randomUUID()));byId('message').textContent='Despesa adicionada.';save();e.target.reset();render();}catch(e){byId('message').textContent=e.message;}});
byId('filter').addEventListener('change',render);render();
