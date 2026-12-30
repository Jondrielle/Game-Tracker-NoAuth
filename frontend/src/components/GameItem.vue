<script setup>

const emit = defineEmits(['delete','view','edit'])
const props = defineProps(
    {
        game: Object
    }
)

function deleteGame(){
    emit('delete',props.game.id)
}

function editGame(){
    emit('edit',props.game)
}

function viewGame(){
    emit('view',props.game.id)
}

</script>

<template>
    <div class="game-card">

        <div class="image-container">
            <img
                v-if="game.cover_url"
                :src="game.cover_url"
                :alt="game.name"
            />
            <p v-else>No Cover Available</p>
        </div>

        <div class="game-info">
            <h3>{{ game.name }}</h3>
            <p>{{ game.platform }}</p>
            <p>{{ game.status }}</p>
        </div>

        <div class="card-actions">
           <button class="view-button" @click="viewGame">
                View Game
            </button>
            <button @click="editGame">
                ✏️
            </button>
            <button @click="deleteGame">
                🗑️
            </button>
        </div>
    </div>
   
</template>

<style scoped>
    .game-card {
        background-color: #1b202d;
        border-radius: 12px;
        overflow: hidden;
        color: white;
    }

    .image-container {
        aspect-ratio: 3 / 4;
        overflow: hidden;
    }

    .image-container img {
        width: 100%;
        height: 100%;
        object-fit: cover;
    }

    .image-container {
        aspect-ratio: 3 / 4;
        overflow: hidden;
        display: flex;
        justify-content: center;
        align-items: center;
        background-color: #292f40;
    }

    .game-info {
        padding: 15px;
    }

    .game-info h3 {
        margin: 0 0 8px;
    }

    .game-info p {
        margin: 5px 0;
        color: #9299ac;
    }

    .card-actions {
        display: flex;
        align-items: center;
        gap: 8px;
        padding: 12px;
    }

    .card-actions button {
        background-color: #303646;
        color: white;
        border: none;
        border-radius: 6px;
        padding: 10px;
    }

    .card-actions button:hover {
        background-color: #454d60;
    }

    .card-actions .view-button {
        background-color: #7654d4;
        flex: 1;
    }
    
</style>