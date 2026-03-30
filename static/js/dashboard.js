function loadData(){

fetch("/api/data")

.then(r=>r.json())

.then(data=>{

document.getElementById("tariff").innerText=data.control.tariff

document.getElementById("balance").innerText=data.meter.balance

document.getElementById("energy").innerText=data.meter.energy

document.getElementById("voltage").innerText=data.meter.voltage

})
}

setInterval(loadData,2000)

loadData()