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
    <h2>Library View</h2>
    <button v-if="!isOpen" @click="setForm(true)">Open Add Form</button>
    <GameItem
      v-for="game in games" 
      :key="game.id"
      :game="game"
      @delete="deleteGame"
      @edit="selectGameForEdit"
      @view="viewGame"
    />

     <GameForm 
      v-if="isOpen"
      @add="addGame"
      @update="updateGame"
      @close="setForm"
      :game= "selectedGame"
    />
</template>