<script setup>
import GameForm from './components/GameForm.vue'
</script>

<template>
  <div class="container">
    <h1 class="title">GAME TRACKER</h1>
    <GameForm/>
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