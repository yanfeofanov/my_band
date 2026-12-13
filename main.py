<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport"
    content="width=device-width, initial-scale=1">
    <title>Портфолио</title>
    <style>
* {margin: 0; padding: 0; box-sizing: border-box;}
        body {
            font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
            background: #fafafa;
            color: #111;
            line-height: 1.6;
            overflow-x: hidden;
        }

        body::before {
            content: '';
            position: fixed;
            inset: -20%;
            z-index: -2;
            background: 
            radial-gradient(circle at 20% 30%, rgba(0,0,0,.18), transparent 40%),
            radial-gradient(circle at 80% 70%, rgba(0,0,0,.12), transparent 40%);
            animation: smoke 16s ease-in-out infinite;
        }
        @keyframes smoke {
            50% {transform: scale(1.2) rotate(6deg);}
        }
        body::after {
            content: '';
            position: fixed;
            inset: -50%;
            z-index: -1;
            background: 
            repeating-linear-gradient(-15deg, transparent 0 90px, rgba(0,0,0,.05) 90px 91px);
        }

        nav {
            position: fixed;
            top: 0; left: 0; width: 100%;
            padding:  16px 6%;
            display: flex;
            justify-content: space-between;
            align-items: center;
            background: rgba(250, 250, 250, .85);
            backdrop-filter: blur(10px);
            border-bottom: 1px solid #ddd;
            z-index: 10;
        }
        .logo {font-weight: 800; font-size: 1.3rem;}
            nav ul {display: flex; gap: 24px; list-style: none;}
            nav a {color: #555; text-decoration: none; font-size: .9rem;}
            nav a:hover {color: #000;}
        .skew {
            background: #fff;
            border: 1px solid #e5e5e5;
            border-radius: 6px;
            transform: skewY(-2deg);
            padding: 50px 40px;
            margin: 40px 0;
            box-shadow: 0 10px 30px
            rgba(0,0,0,.05);
        }
        .skew > * {transform: skewY(2deg);}
        .hero {
            max-width: 1100px;
            margin:  0 auto;
            padding: 120px 6% 40px;
            display: flex;
            align-items: center;
            gap: 40px;
        }
        .hero div {flex: 1;}
        h1 {
            font-size: clamp(2em, 5vw, 3rem);
            line-height:  1.15;
            margin-bottom:  18px;
            letter-spacing: -1px;
        }
    </style>
</head>
<body>
    <nav>
        <span class="logo">ФЯ.</span>
        <ul>
            <li><a href="#about">Обо мне</a></li>
            <li><a href="#skills">Навыки</a></li>
            <li><a href="#works">Проекты</a></li>
            <li><a href="#contact">Контакты</a></li>
        </ul>
    </nav>
    <!--Главный герой, это мы-->
    <header class="hero">
        <div>
            <h1>Привет, я <br>Феофанов Ян</h1>
            <p>Мобильный разработчик, Web-разработчик и дазийнер. 5 лет опыта, 40+ проектов</p>
            <a href="#works" class="btn">Смотреть работы</a>
        </div>
        <!-- Наше фото-->
         <div class="photo"><img src="assets/photo.jpg" alt="Фото"></div>
    </header>
    <!-- Обо мне-->
     <section id="about">
        <div class="skew">
            <div class="label">Обо мне</div>
            <h2>Кто я такой?</h2>
            <!--Необходимо поменять текст про себя-->
            <p style="color:#666">
                Меня зовут Ян. Занимаюсь разработкой мобильных приложений, так же 
                занимаюсь разработокой веб-приложений более 5 лет.
                Люблю чистый код, красиввый дизайн 
            </p>
        </div>
     </section>
     <!--Навыки-->
     <section id="skills">
        <div class="label">Навыки</div>
        <h2>Что я умею</h2>
        <div class="grid">
            <div class="card">
                <h3>Дизайн<h3>
                    <p>Figma, UI/UX</p>
            </div>
        <div class="card">
            <h3>Frontend</h3>
            <p>React, TypeScript</p>
        </div>
        </div>
     </section>
     <!--Проекты-->
     <section id="works">
        <div class="label">Портфолио</div>
        <h2>Мои проекты</h2>
        <div class="grid">
            <div class="project">
                <img src="assets/project1.jpg" alt="Проект 1">
                <div class="info">
                    <h3>E-commerce</h3>
                    <p>Маркетплейс с корзиной</p>
                </div>
            </div>
        </div>
     </section>
     <!--Контакты-->
     <section id="contact">
        <div class="label">Контакты</div>
        <h2>Давайте работать</h2>
        <div class="contact-grid">
            <div>
                <a href="mailto:hello@example.com">hello@example.com</a>
                <a href="https://github.com/username">🦑 github.com/username</a>
            </div>
            <form onsubmit="event.preventDefault(); alert('Отправлено'); this.reset();">
                <input type="text"
                placeholder="Имя" required>
                <input type="email"
                placeholder="Email" required>
                <textarea placeholder="Сообщение..." required></textarea>
                <button>Отправить</button>
            </form>
        </div>
     </section>
</body>
</html>
