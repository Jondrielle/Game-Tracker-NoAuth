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
}, { immediate: true })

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
    <div class="modal-overlay">
        <div class="form-container">
            <h1>Game Form</h1>
            <form @submit.prevent="submitForm">
                <div class="inputs">
                    <label>
                        Name
                        <input v-model="form.name" placeholder="Name"/>
                    </label>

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
                <div class="form-actions">
                    <button type="button" @click="closeForm">X</button>
                    <button type="button" @click="displayGame">Show Game Contents </button>
                    <button type="submit">{{ props.game ? "Save Changes" : "Add Game" }}</button>
                </div>
            </form>
        </div>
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

    .modal-overlay {
    position: fixed;
    inset: 0;
    background-color: rgba(0, 0, 0, 0.7);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 1000;
}

.form-container {
    background-color: #1b202d;
    border-radius: 12px;
    padding: 24px;
    width: 90%;
    max-width: 650px;
    max-height: 90vh;
    overflow-y: auto;
}

.inputs {
    display: flex;
    flex-direction: column;
    gap: 15px;
}

.inputs label {
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.inputs input:not([type="checkbox"]),
.inputs select,
.inputs textarea {
    background-color: #10131c;
    color: #f1f5f9;
    border: 1px solid #303646;
    border-radius: 6px;
    padding: 10px;
    width: 100%;
}

.inputs textarea {
    min-height: 80px;
    resize: vertical;
}

.genre-container {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 10px;
}

.genre-container h3 {
    grid-column: 1 / -1;
}

.genre-container label {
    flex-direction: row;
    align-items: center;
}

.form-actions {
    display: flex;
    justify-content: flex-end;
    gap: 10px;
    margin-top: 24px;
}

.form-actions button {
    background-color: #303646;
    color: white;
    border: none;
    border-radius: 6px;
    padding: 12px 20px;
}

.form-actions .submit-button {
    background-color: #7654d4;
}
</style>