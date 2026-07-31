<script setup lang="ts">
    import TaskTable from './Components/TaskTable.vue'
    import { ref } from 'vue'

    type Task = {
        id: number,
        title: string,
        description: string,
        status: string,
        priority: number,
        due_date: string,
    }

    // todo: show modal with form to add task
    const showAddTask = () => {
        console.log("add task")
    }
</script>

<template>
    <div>
        <h1 class="title">Task App</h1>
        <!-- make a search bar, a ADD option by its side and task list below -->
        <div class="searchbar">
            <input type="text" placeholder="Search tasks...">
            <button onclick="showAddTask()">Add Task</button>
        </div>
        <div class="tasktable">
            <TaskTable />
        </div>
    </div>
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
    
    .title {
        font-size: 2.5rem;
        margin-bottom: 1rem;
        text-align: center;
    }

    .searchbar {
        /* center */
        display: flex;
        justify-content: center;

        /* width */
        width: 80%;
        max-width: 800px;

        /* margin */
        margin: 0 auto;
    }

    .tasktable {
        padding: 1rem;
        /* center */
        display: flex;
        justify-content: center;

        /* width */
        width: 80%;
        max-width: 800px;

        /* margin */
        margin: 0 auto;
    }
</style>
