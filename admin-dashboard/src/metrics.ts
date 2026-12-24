export type Request = {id:number; subject:string; area:string; status:'aberto'|'resolvido'; hours:number};
export function metrics(rows:Request[]){const closed=rows.filter(row=>row.status==='resolvido');return {total:rows.length,open:rows.length-closed.length,resolved:closed.length,average:closed.length?Math.round(closed.reduce((sum,row)=>sum+row.hours,0)/closed.length*10)/10:0};}
export function filterArea(rows:Request[],area:string){return rows.filter(row=>!area||row.area===area);}
