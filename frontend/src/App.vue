<script setup>
</script>

<template>
  <h1 class="title">GAME TRACKER</h1>
  <nav>
    <RouterLink to="/">Library</RouterLink>
  </nav>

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
</style>