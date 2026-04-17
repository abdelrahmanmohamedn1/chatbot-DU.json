from flask import Flask,request,jsonify,render_template_string
import json

app=Flask(__name__)

with open("Data du.json","r",encoding="utf-8") as f:
    data=json.load(f)

data_text=json.dumps(data,ensure_ascii=False).lower()

def bot(msg):
    t=msg.lower()
    for w in t.split():
        if w in data_text:
            i=data_text.find(w)
            r=data_text[i:i+300]
            return r.replace("{","").replace("}","").replace('"',"").replace(",","\n")
    return "NO DATA FOUND"

html="""
<!DOCTYPE html>
<html>
<head>
<title>Delta University</title>

<style>

body{
margin:0;
font-family:Arial;

background: url("/static/bg.jpg.jpg") no-repeat center center fixed;
background-size: cover;
}


.overlay {
    display: none;
}


.title{
position:absolute;
top:20px;
width:100%;
text-align:center;
font-size:40px;
font-weight:bold;
color:white;
letter-spacing:3px;
}

.login{
position:absolute;
top:50%;
left:50%;
transform:translate(-50%,-50%);
background:rgba(255,255,255,0.12);
backdrop-filter:blur(12px);
padding:25px;
border-radius:15px;
width:300px;
text-align:center;
color:white;
}

.login input{
width:90%;
padding:10px;
margin:8px 0;
border:none;
border-radius:10px;
}

.chat{
display:none;
width:430px;
margin:120px auto;
background:rgba(255,255,255,0.12);
backdrop-filter:blur(12px);
border-radius:20px;
padding:20px;
color:white;
}

#box{
height:340px;
overflow-y:auto;
background:rgba(0,0,0,0.35);
padding:10px;
border-radius:10px;
}

.user{
text-align:right;
margin:8px;
padding:8px;
background:#00e5ff33;
border-radius:10px;
}

.bot{
text-align:left;
margin:8px;
padding:8px;
background:#00ff8833;
border-radius:10px;
}

input,button{
padding:10px;
border:none;
border-radius:10px;
}

button{
background:#00e5ff;
cursor:pointer;
}

</style>
</head>

<body>

<div class="overlay"></div>

<div class="title">Delta University</div>

<div class="login" id="loginBox">
<input id="name" placeholder="Enter Name">
<button onclick="login()">Enter</button>
</div>

<div class="chat" id="chatBox">

<div id="box"></div>
<br>
<input id="msg" placeholder="Type message">
<button onclick="send()">Send</button>

</div>

<script>

function login(){
let n=document.getElementById("name").value;
if(n.trim()=="")return;
localStorage.setItem("u",n);
document.getElementById("loginBox").style.display="none";
document.getElementById("chatBox").style.display="block";
}

window.onload=function(){
let u=localStorage.getItem("u");
if(u){
document.getElementById("loginBox").style.display="none";
document.getElementById("chatBox").style.display="block";
}
}

function send(){
let m=document.getElementById("msg").value;
if(m.trim()=="")return;
let b=document.getElementById("box");
let u=localStorage.getItem("u");
b.innerHTML+="<div class='user'>"+u+": "+m+"</div>";
fetch("/chat",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({message:m})})
.then(r=>r.json())
.then(d=>{type(d.reply)});
document.getElementById("msg").value="";
}

function type(t){
let b=document.getElementById("box");
let d=document.createElement("div");
d.className="bot";
b.appendChild(d);
let i=0;
let x=setInterval(()=>{
d.innerHTML+=t[i];
i++;
b.scrollTop=b.scrollHeight;
if(i>=t.length)clearInterval(x);
},10);
}

</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html)

@app.route("/chat",methods=["POST"])
def chat():
    msg=request.json.get("message")
    return jsonify({"reply":bot(msg)})

if __name__=="__main__":
    app.run(debug=True)