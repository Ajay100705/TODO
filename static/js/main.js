const todoListEl = document.getElementById("todo-list");
const emptyEl = document.getElementById("empty");
const form = document.getElementById("todo-form");
const input = document.getElementById("newitem");

// let todos = [
//   { id: 1, label: "Learn JavaScript", done: true },
//   { id: 2, label: "Build a Todo App", done: false },
//   { id: 3, label: "Practice daily", done: false }
// ];

// function renderTodos() {
//   todoListEl.innerHTML = "";

//   if (todos.length === 0) {
//     emptyEl.style.display = "block";
//     return;
//   }

//   emptyEl.style.display = "none";

//   todos.forEach(todo => {
//     const li = document.createElement("li");
//     if (todo.done) li.classList.add("done");

//     const span = document.createElement("span");
//     span.className = "label";
//     span.textContent = todo.label;

//     const actions = document.createElement("div");
//     actions.className = "actions";

//     const toggleBtn = document.createElement("button");
//     toggleBtn.className = "btn-picto";
//     toggleBtn.innerHTML = `<i class="material-icons">
//       ${todo.done ? "check_box" : "check_box_outline_blank"}
//     </i>`;
//     toggleBtn.onclick = () => toggleTodo(todo.id);

//     const deleteBtn = document.createElement("button");
//     deleteBtn.className = "btn-picto";
//     deleteBtn.innerHTML = `<i class="material-icons">delete</i>`;
//     deleteBtn.onclick = () => deleteTodo(todo.id);

//     actions.append(toggleBtn, deleteBtn);
//     li.append(span, actions);
//     todoListEl.appendChild(li);
//   });
// }

function addTodo(label) {
  todos.push({
    id: Date.now(),
    label,
    done: false
  });
  renderTodos();
}

function toggleTodo(id) {
  const todo = todos.find(t => t.id === id);
  todo.done = !todo.done;
  renderTodos();
}

function deleteTodo(id) {
  todos = todos.filter(t => t.id !== id);
  renderTodos();
}

// form.addEventListener("submit", e => {
//   e.preventDefault();
//   const value = input.value.trim();
//   if (!value) return;
//   addTodo(value);
//   input.value = "";
// });

renderTodos();
