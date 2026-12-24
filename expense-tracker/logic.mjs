export const categories = ['Alimentação','Transporte','Equipamentos','Outros'];
export function expense(description, amount, category, id) {
  const cents = Math.round(Number(amount)*100);
  if (typeof description !== 'string' || !description.trim() || description.trim().length > 80 || !Number.isSafeInteger(cents) || cents <= 0 || cents > 100000000 || !categories.includes(category)) throw new Error('Revise descrição, categoria e valor.');
  return {id, description:description.trim(), cents, category};
}
export function summarize(items, filter='') {
  const visible = items.filter(item=>!filter||item.category===filter);
  return {visible,total:visible.reduce((sum,item)=>sum+item.cents,0)};
}
