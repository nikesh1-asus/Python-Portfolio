// Script of All Changes Made in the Website


 //DOM READY
const sections = document.querySelectorAll("section");
const navLinks = document.querySelectorAll("nav a");

window.addEventListener("scroll", () => {
    let current = "";
    sections.forEach(section => {
        const sectionTop = section.offsetTop - 60;
        if (pageYOffset >= sectionTop) {
            current = section.getAttribute("id");
        }
    });

    navLinks.forEach(link => {
        link.classList.remove("active");
        if (link.getAttribute("href") === "#" + current) {
            link.classList.add("active");
        }
    });
});


// Services Scroll 
function openModal(service) {
    let title = document.getElementById("modal-title");
    let content = document.getElementById("modal-content");

    if (service === "web") {
        title.innerText = "Web Developer";
        content.innerHTML = `
          <li>Designing and implementing user interfaces.</li>
          <li>Developing back-end infrastructure.</li>
          <li>Integrating data services.</li>
          <li>Optimizing performance and ensuring security.</li>
        `;
    }

    if (service === "uiux") {
        title.innerText = "UI/UX Design";
        content.innerHTML = `
          <li>Researching user behavior and preferences.</li>
          <li>Designing intuitive and engaging interfaces.</li>
          <li>Prototyping and wireframing.</li>
          <li>Collaborating with cross-functional teams.</li>
        `;
    }

    if (service === "photo") {
        title.innerText = "Photography";
        content.innerHTML = `
          <li>Capturing and composing visual content.</li>
          <li>Editing and enhancing images and footage.</li>
          <li>Planning shoots and scouting locations.</li>
          <li>Collaborating with clients and creative teams.</li>
        `;
    }

    document.getElementById("modal").style.display = "block";
}

function closeModal() {
    document.getElementById("modal").style.display = "none";
}

//Dark Mode Script
document.addEventListener("DOMContentLoaded", function () {

const toggleBtn = document.getElementById("darkModeToggle");
if (!toggleBtn) return;

if (localStorage.getItem("darkMode") === "enabled") {
    document.body.classList.add("dark");
    toggleBtn.textContent = "☀️";
}

toggleBtn.addEventListener("click", () => {
    document.body.classList.toggle("dark");

    if (document.body.classList.contains("dark")) {
        localStorage.setItem("darkMode", "enabled");
        toggleBtn.textContent = "☀️";
    } else {
        localStorage.setItem("darkMode", "disabled");
        toggleBtn.textContent = "🌙";
    }
});

});
//Toogle Script
function showEducation() {
    document.getElementById("education").style.display = "block";
    document.getElementById("work").style.display = "none";
    setActive(0);
  }

  function showWork() {
    document.getElementById("education").style.display = "none";
    document.getElementById("work").style.display = "block";
    setActive(1);
  }

  function setActive(index) {
    const tabs = document.querySelectorAll(".tab");
    tabs.forEach(tab => tab.classList.remove("active"));
    tabs[index].classList.add("active");
  }
  //Toogle Script for Animation
  document.addEventListener("DOMContentLoaded", function () {

    const words = ["Nikesh", "a Developer", "a Python Enthusiastic"];
    let wordIndex = 0;
    let charIndex = 0;
    let isDeleting = false;

    const typingElement = document.querySelector(".typing");

    if (!typingElement) return;

    function typeEffect() {
        const currentWord = words[wordIndex];

        if (!isDeleting) {
            typingElement.textContent = currentWord.substring(0, charIndex++);
            if (charIndex > currentWord.length) {
                isDeleting = true;
                setTimeout(typeEffect, 1200);
                return;
            }
        } else {
            typingElement.textContent = currentWord.substring(0, charIndex--);
            if (charIndex < 0) {
                isDeleting = false;
                wordIndex = (wordIndex + 1) % words.length;
            }
        }

        setTimeout(typeEffect, isDeleting ? 60 : 100);
    }

    typeEffect();
});

  function toggleSkills() {
    const content = document.getElementById("skillContent");
    content.style.display =
        content.style.display === "none" ? "block" : "none";
}


//Scroll Script for Smooth Scrolling
window.addEventListener("scroll", function() {
  let btn = document.getElementById("scrollTopBtn");

  if (window.scrollY > 100) {
    btn.style.display = "block";
  } else {
    btn.style.display = "none";
  }
});

document.getElementById("scrollTopBtn").addEventListener("click", function() {
  window.scrollTo({
    top: 0,
    behavior: "smooth"
  });
});


// Animate project cards on scroll
const projectCards = document.querySelectorAll('.project-card');

function showProjects() {
    const triggerBottom = window.innerHeight * 0.85; // 85% viewport height
    projectCards.forEach(card => {
        const cardTop = card.getBoundingClientRect().top;
        if(cardTop < triggerBottom) {
            card.classList.add('show');
        }
    });
}

window.addEventListener('scroll', showProjects);
window.addEventListener('load', showProjects);
