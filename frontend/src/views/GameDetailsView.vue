<script setup>
    import {ref,onMounted} from 'vue'

    const game = ref({})

    import { useRoute } from 'vue-router'

    const route = useRoute()

    const API_URL = import.meta.env.VITE_API_URL

    async function fetchGame(id){
        try{
            const response = await fetch(`${API_URL}/${id}`)

            if(!response.ok){
            throw new Error(`Response error: ${response.status}`)
            }

            game.value = await response.json()

            console.log(`Game: ${game.value}`)

        }catch(err){
            console.error(`Error: `,err.message)
        }
    }

    onMounted(() => fetchGame(route.params.id))

</script>

<template>
    <h2>Game Detail Page</h2>
    <h2>{{ game.name }}</h2>
    <p>{{ game.cover_url }}</p>
    <p>{{ game.notes }}</p>
    <p>{{ game.rating }}</p>
    <p>{{ game.platform}}</p>
    <p>{{ game.release_date}}</p>
    <p>{{ game.status}}</p>
    <p>{{ game.synopsis}}</p>
    <p>{{ game.date_completed}}</p>

</template>