const KEY = "taches";
let taches = JSON.parse(localStorage.getItem(KEY) || "null") || [
  { texte: "Exemple de tâche", fait: false },
];
const liste = document.getElementById("list");
const compteur = document.getElementById("count");

function sauver() {
  localStorage.setItem(KEY, JSON.stringify(taches));
}

function afficher() {
  liste.innerHTML = "";
  taches.forEach((t, i) => {
    const li = document.createElement("li");
    if (t.fait) li.className = "done";
    const cb = document.createElement("input");
    cb.type = "checkbox";
    cb.checked = t.fait;
    cb.onchange = () => { t.fait = cb.checked; sauver(); afficher(); };
    const s = document.createElement("span");
    s.textContent = t.texte;
    const b = document.createElement("button");
    b.textContent = "Supprimer";
    b.onclick = () => { taches.splice(i, 1); sauver(); afficher(); };
    li.append(cb, s, b);
    liste.append(li);
  });
  const restantes = taches.filter((t) => !t.fait).length;
  compteur.textContent = `${restantes} tâche(s) restante(s) sur ${taches.length}`;
}

document.getElementById("form").onsubmit = (e) => {
  e.preventDefault();
  const champ = document.getElementById("input");
  const texte = champ.value.trim();
  if (!texte) return;
  taches.push({ texte, fait: false });
  champ.value = "";
  sauver();
  afficher();
};

afficher();
