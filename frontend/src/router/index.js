import { createRouter, createWebHistory } from 'vue-router'
import LibraryView from '../views/LibraryView.vue'
import GameDetailsView from '../views/GameDetailsView.vue'

const routes = [
    {
        path: '/',
        component: LibraryView
    },
    {
        path: '/games/:id',
        component: GameDetailsView
    }
]

const router = createRouter({
    history: createWebHistory(),
    routes: routes
})

export default router