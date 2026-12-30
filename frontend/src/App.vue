<script setup>
</script>

<template>
  <h1 class="title">GAME TRACKER</h1>
  <nav>
    <RouterLink to="/">Library</RouterLink>
  </nav>

  <hr class="divider"/>

  <RouterView />
</template>

<style scoped>
  .title{
    font-size: 40px;
  }

  .container{
    display:flex;
    flex-direction:column;
  }
  
  .divider{
    margin-top:10px;
    margin-bottom:10px;
  }
</style>