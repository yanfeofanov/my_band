<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport"
    content="width=device-width, initial-scale=1">
    <title>Портфолио</title>
    <style>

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
