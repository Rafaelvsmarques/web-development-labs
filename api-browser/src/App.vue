<script setup>
import {ref,computed,onMounted} from 'vue';import {search,validate} from './search.mjs';
const items=ref([]),query=ref(''),loading=ref(false),error=ref('');const results=computed(()=>search(items.value,query.value));
async function load(){loading.value=true;error.value='';try{const response=await fetch(import.meta.env.BASE_URL+'services.json',{signal:AbortSignal.timeout(5000)});if(!response.ok)throw new Error('HTTP '+response.status);items.value=validate(await response.json());}catch{error.value='Não foi possível consultar os serviços.';}finally{loading.value=false;}}
onMounted(load);
</script>
<template><main><h1>Consulta de serviços</h1><p>Consumo de uma resposta JSON local, sem APIs pagas.</p><label>Filtrar serviços <input v-model="query" placeholder="Suporte, sistemas..."></label> <button @click="load" :disabled="loading">Recarregar</button><p v-if="loading" role="status">Carregando...</p><p v-else-if="error" role="alert">{{error}}</p><template v-else><p>{{results.length}} resultado(s)</p><article v-for="item in results" :key="item.id"><h2>{{item.name}}</h2><p>{{item.department}} · {{item.channel}}</p></article></template></main></template>
<style>body{font:16px system-ui;margin:0;color:#17283b;background:#f5f7fa}main{max-width:720px;margin:auto;padding:28px 16px}input,button{font:inherit;padding:8px}button{background:#096d77;color:white;border:0;border-radius:4px}article{background:white;padding:12px 18px;margin:10px 0;border:1px solid #dce5ee;border-radius:6px}h2{font-size:1.1rem}</style>
