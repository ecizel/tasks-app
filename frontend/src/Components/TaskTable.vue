<script setup lang="ts">
    import { ref, onMounted } from 'vue'

    const API_URL = "http://localhost:8000/api"

    type Task = {
        id: number,
        title: string,
        description: string,
        status: string,
        priority: number,
        due_date: string,
    }

    const tasks = ref<Task[]>([])
    const loading = ref(false)
    const error = ref<string | null>(null)

    const fetchTasks = async () => {
        loading.value = true
        error.value = null
        
        try {
            const response = await fetch(API_URL + "/tasks")
            
            if (!response.ok) {
                throw new Error("Failed to fetch tasks: " + response.statusText)
            }

            const data = await response.json()
            tasks.value = data
            
        } catch (err) {
            console.error(err)
            error.value = "Failed to fetch tasks"
            
        } finally {
            loading.value = false
        }

    }

    // todo: show modal with form to add task
    const showAddTask = () => {
        console.log("add task")
    }

    const deleteTask = async (id: number) => {
        try {
            const response = await fetch(API_URL + `/tasks/${id}`, {
                method: "DELETE",
            })

            if (!response.ok) {
                throw new Error("Failed to delete task: " + response.statusText)
            }

            await fetchTasks()
            
        } catch (err) {
            console.error(err)
            error.value = "Failed to delete task"
        }
    }

    onMounted(() => {
        fetchTasks()
    })
</script>

<template>
    <table>
        <thead>
            <tr>
                <th>ID</th>
                <th>Title</th>
                <th>Description</th>
                <th>Status</th>
                <th>Priority</th>
                <th>Due Date</th>
            </tr>
        </thead>
        <tbody>
            <tr v-for="task in tasks" :key="task.id">
                <td>{{ task.id }}</td>
                <td>{{ task.title }}</td>
                <td>{{ task.description }}</td>
                <td>{{ task.status }}</td>
                <td>{{ task.priority }}</td>
                <td>{{ task.due_date }}</td>
                <td>
                    <!-- <button @click="showAddTask()">Edit</button> -->
                    <button @click="deleteTask(task.id)">Delete</button>
                </td>
            </tr>
        </tbody>
    </table>
</template>

<style>
    html, body {
        height: 100%;
        margin: 0;
        background-color: #222;
        color: #fff;
        font-family: Avenir, Helvetica, Arial, sans-serif;
        -webkit-font-smoothing: antialiased;
    }
    
</style>