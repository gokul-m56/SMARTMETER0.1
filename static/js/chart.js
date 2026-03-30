var ctx=document.getElementById("energyChart")

var chart=new Chart(ctx,{

type:"line",

data:{
labels:[],
datasets:[{

label:"Energy",

data:[]

}]
},

options:{}

})


function updateChart(val){

chart.data.labels.push("")

chart.data.datasets[0].data.push(val)

chart.update()

}