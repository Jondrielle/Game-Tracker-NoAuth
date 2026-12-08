<script setup>

import {ref, watch} from 'vue'

const props = defineProps({
        game: Object
    }
)

const emit = defineEmits(["add","update","close"])

const form = ref({
    name: "",
    synopsis: "",
    status: "",
    rating: null,
    release_date: "",
    notes: "",
    platform: "",
    genres: [],
    date_completed: null,
    cover_url: ""
})

watch(() => props.game, (game) => {
    if (game) {
        form.value = {
            ...game,
            genres: [...(game.genres ?? [])]
        }
    }
    else{
        form.value = {
            name: "",
            synopsis: "",
            status: "",
            rating: null,
            release_date: "",
            notes: "",
            platform: "",
            genres: [],
            date_completed: null,
            cover_url: ""
        }
    }
})

const genres = [
    "Action",
    "Adventure",
    "Horror",
    "RPG",
    "Simulation",
    "Strategy",
    "Sports",
    "Puzzle"
]

function submitForm() {
    if (props.game) {
        emit("update", form.value)
    } else {
        emit("add", form.value)
    }

}

function displayGame(){
    console.log(props.game)
}

function closeForm(){
    emit('close',false)
}

</script>

<template>
    <div class="form-container">
        <h1>Game Form</h1>
        <form @submit.prevent="submitForm">
            <div class="inputs">
                <label>Name</label>
                <input v-model="form.name" placeholder="Name"/>

                <label>
                    Synopsis
                    <textarea v-model="form.synopsis"></textarea>
                </label>
                

                <label>
                    Status
                    <select v-model="form.status">
                        <option disabled value="">Select a status</option>
                        <option>Backlog</option>
                        <option>Playing</option>
                        <option>Completed</option>
                        <option>Dropped</option>
                    </select>
                </label>

                <label>
                    Rating
                    <input type="number" min="1" max="5" v-model="form.rating"/>
                </label>
            
                <label>
                    Release Date
                    <input type="date" v-model="form.release_date"/>
                </label>

                <label>
                    Notes
                    <textarea v-model="form.notes"></textarea>
                </label>
                
                <label>
                    Platform
                    <select v-model="form.platform">
                        <option disabled value="">Select a platform</option>
                        <option>Playstation</option>
                        <option>Switch</option>
                        <option>Xbox</option>
                        <option>PC</option>
                    </select>
                </label>

                <label>
                    Cover URL
                    <input type="url" v-model="form.cover_url"/>
                </label>

                <div class="genre-container">
                    <h3>Genres</h3>

                    <label v-for="genre in genres" :key="genre">
                        <input
                            type="checkbox"
                            v-model="form.genres"
                            :value="genre"
                        />
                        {{ genre }}
                    </label>
                </div>
                
                <label v-if="form.status === 'Completed'">
                    Completion Date
                    <input type="date" v-model="form.date_completed"/>
                </label>
            </div>
            <button type="button" @click="closeForm">X</button>
            <button type="button" @click="displayGame">Show Game Contents </button>
            <button type="submit">{{ props.game ? "Save Changes" : "Add Game" }}</button>
        </form>
    </div>
</template>

<style scoped>
    .form-container{
        display:flex;
        flex-direction: column;
        border-radius: 5px;
        border: 2px red solid;
        padding:20px;
    }

    .inputs{
        display:flex;
        flex-direction: column;
        gap:10px;
    }
</style>