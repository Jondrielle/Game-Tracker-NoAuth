<script setup>

import {ref,onMounted} from 'vue'
import GameForm from './components/GameForm.vue'

const API_URL = import.meta.env.VITE_API_URL

const games = ref([])

// async function fetchGame(){

// }

async function fetchGames(){
  try{
    const response = await fetch(`${API_URL}/`)

    if(!response.ok){
      throw new Error(`Response error: ${response.status}`)
    }

    games.value = await response.json()

  }catch(err){
    console.error(`Error: ${err.message}`)
  }
}

async function addGame(gameData){
  try{
    const response = await fetch(`${API_URL}/game`,{
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify(gameData)
    })
    
    console.log(API_URL)
    if(!response.ok){
      throw new Error(`Response error: ${response.status}`)
    }
      
    const data = await response.json()
    console.log(data)

    await fetchGames()

  }catch(err){
    console.error(`Error: ${err.message}`)
  }
}

async function deleteGame(id){
  try{
    const response = await fetch(`${API_URL}/game/${id}`,{
      method: "DELETE"
    })

    if(!response.ok){
      throw new Error(`Response error: ${response.status}`)
    }

    await fetchGames()
  }catch(err){
    console.error(`Error: ${err.message}`)
  }
}

// async function updateGame(){
//   try{

//   }catch(err){

//   }
// }

onMounted(fetchGames)
</script>

<template>
  <div class="container">
    <h1 class="title">GAME TRACKER</h1>
    <GameForm 
      @add="addGame"
    />

    <div v-for="game in games" :key="game.id">
      <h2>{{ game.name }}</h2>
      <p>{{ game.status }}</p>

      <button @click="deleteGame(game.id)">
        Delete
      </button>
    </div>
  </div>
  
</template>

<style scoped>
  .title{
    font-size: 40px;
  }

  .container{
    display:flex;
    flex-direction:column;
  }
</style>