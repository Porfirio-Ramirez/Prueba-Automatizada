const taskInput = document.getElementById("taskInput");
const addTaskBtn = document.getElementById("addTaskBtn");
const taskList = document.getElementById("taskList");
const pendingCount = document.getElementById("pendingCount");
const filters = document.querySelectorAll(".filter");
const clearCompleted = document.getElementById("clearCompleted");

let tasks = JSON.parse(localStorage.getItem("tasks")) || [];
let currentFilter = "all";

function renderTasks() {
    taskList.innerHTML = "";

    const filteredTasks = tasks.filter(task => {
        if (currentFilter === "pending") return !task.completed;
        if (currentFilter === "completed") return task.completed;
        return true;
    });

    filteredTasks.forEach(task => {
        const realIndex = tasks.indexOf(task);

        const li = document.createElement("li");
        li.className = task.completed ? "completed" : "";

        const checkbox = document.createElement("input");
        checkbox.type = "checkbox";
        checkbox.checked = task.completed;
        checkbox.addEventListener("change", () => toggleComplete(realIndex));

        const span = document.createElement("span");
        span.textContent = task.text;
        span.contentEditable = true;
        span.addEventListener("blur", () => editTask(realIndex, span.textContent));

        const deleteBtn = document.createElement("button");
        deleteBtn.textContent = "🗑️";
        deleteBtn.classList.add("delete");
        deleteBtn.addEventListener("click", () => deleteTask(realIndex));

        const actions = document.createElement("div");
        actions.classList.add("task-actions");
        actions.appendChild(deleteBtn);

        li.appendChild(checkbox);
        li.appendChild(span);
        li.appendChild(actions);

        taskList.appendChild(li);
    });

    updatePendingCount();
    localStorage.setItem("tasks", JSON.stringify(tasks));
}

function addTask() {
    const text = taskInput.value.trim();
    if (text === "") {
        alert("Por favor escribe una tarea válida");
        return;
    }

    tasks.push({ text, completed: false });
    taskInput.value = "";
    renderTasks();
}

function toggleComplete(index) {
    tasks[index].completed = !tasks[index].completed;
    renderTasks();
}

function deleteTask(index) {
    tasks.splice(index, 1);
    renderTasks();
}

function editTask(index, newText) {
    tasks[index].text = newText.trim() || tasks[index].text;
    localStorage.setItem("tasks", JSON.stringify(tasks));
}

function updatePendingCount() {
    const count = tasks.filter(task => !task.completed).length;
    pendingCount.textContent = `Tareas pendientes: ${count}`;
}

addTaskBtn.addEventListener("click", addTask);

taskInput.addEventListener("keypress", e => {
    if (e.key === "Enter") addTask();
});

filters.forEach(btn => {
    btn.addEventListener("click", () => {
        filters.forEach(b => b.classList.remove("active"));
        btn.classList.add("active");
        currentFilter = btn.dataset.filter;
        renderTasks();
    });
});

clearCompleted.addEventListener("click", () => {
    tasks = tasks.filter(task => !task.completed);
    renderTasks();
});

renderTasks();

