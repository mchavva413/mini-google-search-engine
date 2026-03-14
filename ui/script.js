async function search() {

const q = document.getElementById("searchBox").value

if(q.trim() === "") return

const res = await fetch(`/search?q=${q}`)
const data = await res.json()

const resultsDiv = document.getElementById("results")
resultsDiv.innerHTML = ""

data.results.forEach(r => {

resultsDiv.innerHTML += `

<div class="result">

<a href="${r.url}" target="_blank">${r.title}</a>

<p>${r.url}</p>

<p>${r.snippet}</p>

</div>

`

})

}


async function getSuggestions(){

const q = document.getElementById("searchBox").value

if(q.length < 2){

document.getElementById("suggestions").innerHTML=""
return

}

const res = await fetch(`/suggest?q=${q}`)
const data = await res.json()

const box = document.getElementById("suggestions")

box.innerHTML=""

data.suggestions.forEach(s =>{

box.innerHTML += `<div onclick="fill('${s}')">${s}</div>`

})

}


function fill(text){

document.getElementById("searchBox").value = text
document.getElementById("suggestions").innerHTML = ""

search()

}
