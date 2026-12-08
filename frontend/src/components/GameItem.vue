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
    <div>
        {{ game.name }}
        {{ game.platform }}
        <button @click="deleteGame">
            Delete
        </button>
        <button @click="viewGame">
            View Game
        </button>
        <button @click="editGame">
            Edit Game
        </button>
    </div>
   
</template>