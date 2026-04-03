<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title>Kuis IT SMA</title>
    <style>
        body {
            font-family: Arial;
            background: linear-gradient(to right, #4facfe, #00f2fe);
            padding: 20px;
        }
        .container {
            background: white;
            padding: 20px;
            border-radius: 15px;
            max-width: 600px;
            margin: auto;
            box-shadow: 0 10px 25px rgba(0,0,0,0.2);
        }
        h1 {
            text-align: center;
        }
        button {
            margin-top: 20px;
            padding: 12px;
            width: 100%;
            background: #007bff;
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 16px;
        }
        button:hover {
            background: #0056b3;
        }
        #result {
            margin-top: 20px;
            font-size: 18px;
            text-align: center;
            font-weight: bold;
        }
    </style>
</head>
<body>

<div class="container">
    <h1>Kuis Dunia IT (SMA)</h1>

    <form id="quizForm">
        <p>1. Apa kepanjangan dari CPU?</p>
        <input type="radio" name="q1" value="a"> Central Processing Unit<br>
        <input type="radio" name="q1" value="b"> Computer Personal Unit<br>
        <input type="radio" name="q1" value="c"> Central Program Utility<br>

        <p>2. Bahasa pemrograman untuk web?</p>
        <input type="radio" name="q2" value="a"> Python<br>
        <input type="radio" name="q2" value="b"> HTML<br>
        <input type="radio" name="q2" value="c"> C++<br>

        <p>3. Fungsi RAM?</p>
        <input type="radio" name="q3" value="a"> Penyimpanan permanen<br>
        <input type="radio" name="q3" value="b"> Penyimpanan sementara<br>
        <input type="radio" name="q3" value="c"> Internet<br>

        <p>4. Apa itu Internet?</p>
        <input type="radio" name="q4" value="a"> Jaringan komputer global<br>
        <input type="radio" name="q4" value="b"> Aplikasi<br>
        <input type="radio" name="q4" value="c"> Hardware<br>

        <p>5. Apa itu coding?</p>
        <input type="radio" name="q5" value="a"> Menulis program<br>
        <input type="radio" name="q5" value="b"> Bermain game<br>
        <input type="radio" name="q5" value="c"> Edit foto<br>

        <button type="button" onclick="hitungSkor()">Kirim Jawaban</button>
    </form>

    <div id="result"></div>
</div>

<script>
function hitungSkor() {
    let skor = 0;

    let jawaban = {
        q1: "a",
        q2: "b",
        q3: "b",
        q4: "a",
        q5: "a"
    };

    let form = document.forms["quizForm"];

    for (let q in jawaban) {
        let pilihan = form[q].value;
        if (pilihan === jawaban[q]) {
            skor += 20;
        }
    }

    let hasil = document.getElementById("result");
    hasil.innerHTML = "Skor kamu: " + skor + "/100";

    if (skor === 100) {
        hasil.innerHTML += "<br>🔥 Keren banget!";
    } else if (skor >= 60) {
        hasil.innerHTML += "<br>👍 Lumayan!";
    } else {
        hasil.innerHTML += "<br>😅 Belajar lagi ya!";
    }
}
</script>

</body>
</html>