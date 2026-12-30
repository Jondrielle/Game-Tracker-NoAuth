<script setup>
import GameForm from '../components/GameForm.vue'
import GameItem from '../components/GameItem.vue'

import { useRouter } from 'vue-router'

const router = useRouter()

import {ref,onMounted} from 'vue'

const API_URL = import.meta.env.VITE_API_URL

const isOpen = ref(false)
const games = ref([])

const selectedGame = ref(null)

function viewGame(id){
    router.push(`/games/${id}`)
}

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

    if (selectedGame.value?.id === id) {
      selectedGame.value = null
    }

    await fetchGames()
  }catch(err){
    console.error(`Error: ${err.message}`)
  }
}

async function updateGame(gameData){
  try{
    const response = await fetch(`${API_URL}/game/${selectedGame.value.id}`,{
      method: "PATCH",
      headers: {
        "Content-Type":"application/json"
      },
      body: JSON.stringify(gameData)
    })


    if(!response.ok){
      throw new Error(`Error: ${response.status}`)
    }

    selectedGame.value = null

    await fetchGames()

  }catch(err){
    console.error(`Error: ${err.message}`)
  }
}

function selectGameForEdit(game){
  selectedGame.value = {
    ...game,
    genres: [...game.genres]
  }

  isOpen.value = true
}

function setForm(settingValue){
  isOpen.value = settingValue
}

onMounted(fetchGames)
</script>

<template>
  <main class="library-container">
    <!-- All your existing template content -->
    <div class="library-header">
      <div>
          <h2>My Library</h2>
          <p>Track your games. Own your backlog</p>
      </div>

      <button class="add-button" v-if="!isOpen" @click="setForm(true)">
          Add Game
      </button>
    </div>

    <div class="stats">

    </div>
    <input class="search-bar" placeholder="🔍 Search your library..."/>
    <div class="filters">
      <button>All games</button>
      <button>Playing</button>
      <button>Completed</button>
      <button>Backlog</button>
    </div>
   
    <div class="games">
      <GameItem
        v-for="game in games" 
        :key="game.id"
        :game="game"
        @delete="deleteGame"
        @edit="selectGameForEdit"
        @view="viewGame"
      />
    </div>

     <GameForm 
      v-if="isOpen"
      @add="addGame"
      @update="updateGame"
      @close="setForm"
      :game= "selectedGame"
    />
  </main>
</template>

<style scoped>
  .library-container {
    max-width: 1400px;
    margin: 0 auto;
    padding: 24px;
  }

  .library-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 24px;
  }

  .search-bar {
    border-radius: 5px;
    width: 100%;
    max-width: 500px;
    padding: 12px;
  }

  .filters {
    display: flex;
    gap: 10px;
    margin: 20px 0;
  }

  .games {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 15px;
  }

  .library-header .add-button {
    background-color: #7654d4;
    flex: .25;
    border-radius: 5px;
  }
</style>