
const mockUser = {
    name: "Aziza Karimova",
    email: "aziza@example.com",
    avatar: "AK",
  };
  
  const mockModules = [
    {
      id: 1,
      title: "First 6 Months",
      progress: 45,
      months: [
        {
          id: 1,
          number: 1,
          name: "Month 1",
          status: "completed",
          lessons: generateLessons(12, "completed"),
        },
        {
          id: 2,
          number: 2,
          name: "Month 2",
          status: "completed",
          lessons: generateLessons(12, "completed"),
        },
        {
          id: 3,
          number: 3,
          name: "Month 3",
          status: "current",
          lessons: generateLessons(12, "mixed"),
        },
        {
          id: 4,
          number: 4,
          name: "Month 4",
          status: "locked",
          lessons: generateLessons(12, "locked"),
        },
        {
          id: 5,
          number: 5,
          name: "Month 5",
          status: "locked",
          lessons: generateLessons(12, "locked"),
        },
        {
          id: 6,
          number: 6,
          name: "Month 6",
          status: "locked",
          lessons: generateLessons(12, "locked"),
        },
      ],
    },
    {
      id: 2,
      title: "Second 6 Months",
      progress: 0,
      months: [
        {
          id: 7,
          number: 1,
          name: "Month 7",
          status: "locked",
          lessons: generateLessons(12, "locked"),
        },
        {
          id: 8,
          number: 2,
          name: "Month 8",
          status: "locked",
          lessons: generateLessons(12, "locked"),
        },
        {
          id: 9,
          number: 3,
          name: "Month 9",
          status: "locked",
          lessons: generateLessons(12, "locked"),
        },
        {
          id: 10,
          number: 4,
          name: "Month 10",
          status: "locked",
          lessons: generateLessons(12, "locked"),
        },
        {
          id: 11,
          number: 5,
          name: "Month 11",
          status: "locked",
          lessons: generateLessons(12, "locked"),
        },
        {
          id: 12,
          number: 6,
          name: "Month 12",
          status: "locked",
          lessons: generateLessons(12, "locked"),
        },
      ],
    },
  ];
  
  function generateLessons(count, type) {
    const lessons = [];
    for (let i = 1; i <= count; i++) {
      let status = "locked";
      if (type === "completed") {
        status = "completed";
      } else if (type === "mixed") {
        if (i <= 7) status = "completed";
        else if (i === 8) status = "current";
        else status = "locked";
      }
  
      lessons.push({
        id: i,
        order: i,
        title: `Lesson ${i}: Introduction to Topic ${i}`,
        duration: "15 min",
        status: status,
      });
    }
    return lessons;
  }
  
  // ========================================
  // LOGIN PAGE
  // ========================================
  
  function initLogin() {
    // Login is handled by Django - no JS interception needed
    // The form submits directly to the server via POST
    const loginForm = document.getElementById("loginForm");
    if (!loginForm) return;

    // Optional: Add loading state on submit
    loginForm.addEventListener("submit", function () {
      const submitBtn = loginForm.querySelector('button[type="submit"]');
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.textContent = "Signing in...";
      }
    });
  }
  
  // ========================================
  // DASHBOARD
  // ========================================
  
  let currentView = "empty"; // 'empty', 'courses', 'practice', etc.
  let selectedMonth = null;
  let selectedLesson = null;
  
  function initDashboard() {
    // Check if user is logged in (for demo purposes)
    let user = JSON.parse(localStorage.getItem("user") || "null");
    if (!user) {
      user = mockUser; // Use mock for demo
    }
  
    // Update user info in header
    const userNameEl = document.querySelector(".user-name");
    const userAvatarEl = document.querySelector(".user-avatar");
    if (userNameEl) userNameEl.textContent = user.name;
    if (userAvatarEl) userAvatarEl.textContent = user.avatar;
  
    // Initialize sidebar
    initSidebar();
  
    // Initialize mobile menu
    initMobileMenu();
  
    // Initialize logout
    initLogout();
  
    // Show empty state initially
    showEmptyState();
  }
  
  // ========================================
  // SIDEBAR
  // ========================================
  
  function initSidebar() {
    const sidebar = document.querySelector(".sidebar");
    const toggleBtn = document.querySelector(".sidebar-toggle");
  
    // Toggle sidebar collapse
    if (toggleBtn) {
      toggleBtn.addEventListener("click", function () {
        sidebar.classList.toggle("collapsed");
        localStorage.setItem(
          "sidebarCollapsed",
          sidebar.classList.contains("collapsed"),
        );
      });
    }
  
    // Restore sidebar state
    const isCollapsed = localStorage.getItem("sidebarCollapsed") === "true";
    if (isCollapsed && window.innerWidth > 768) {
      sidebar.classList.add("collapsed");
    }
  
    // Navigation items
    const navItems = document.querySelectorAll(".nav-link");
    navItems.forEach((item) => {
      item.addEventListener("click", handleNavClick);
    });
  }
  
  function handleNavClick(e) {
    const navLink = e.currentTarget;
    const hasSubmenu = navLink.classList.contains("has-submenu");
    const section = navLink.dataset.section;
  
    if (hasSubmenu) {
      // Toggle submenu
      e.preventDefault();
      navLink.classList.toggle("expanded");
      const submenu = navLink.nextElementSibling;
      if (submenu && submenu.classList.contains("nav-submenu")) {
        submenu.classList.toggle("show");
      }
    } else if (section) {
      // Navigate to section
      setActiveNav(navLink);
      navigateToSection(section);
  
      // Close mobile menu
      closeMobileMenu();
    }
  }
  
  function setActiveNav(activeLink) {
    const allLinks = document.querySelectorAll(".nav-link");
    allLinks.forEach((link) => {
      if (!link.classList.contains("has-submenu")) {
        link.classList.remove("active");
      }
    });
    activeLink.classList.add("active");
  }
  
  function navigateToSection(section) {
    currentView = section;
  
    // Update header title
    const headerTitle = document.querySelector(".header-title h2");
    const titles = {
      empty: "Dashboard",
      "my-courses": "My Courses",
      live: "Live Sessions",
      practice: "Practice",
      knowledge: "Knowledge Base",
      profile: "Profile",
    };
    if (headerTitle) {
      headerTitle.textContent = titles[section] || "Dashboard";
    }
  
    // Show appropriate content
    switch (section) {
      case "my-courses":
        showCoursesContent();
        break;
      case "live":
        showPlaceholder("Live Sessions", "Live sessions will appear here");
        break;
      case "practice":
        showPlaceholder("Practice Exercises", "Practice exercises coming soon");
        break;
      case "knowledge":
        showPlaceholder("Knowledge Base", "Knowledge base coming soon");
        break;
      case "profile":
        showPlaceholder("Your Profile", "Profile settings coming soon");
        break;
      default:
        showEmptyState();
    }
  }
  
  // ========================================
  // CONTENT VIEWS
  // ========================================
  
  function showEmptyState() {
    const mainBody = document.querySelector(".main-body");
    mainBody.innerHTML = `
      <div class="empty-state">
        <svg class="empty-state-icon" viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg">
          <circle cx="60" cy="60" r="50" stroke="#0042FF" stroke-width="2" opacity="0.2"/>
          <path d="M40 60L55 75L80 45" stroke="#0042FF" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" opacity="0.3"/>
        </svg>
        <h3>Welcome to NAVI</h3>
        <p>Choose a section from the menu to get started</p>
      </div>
    `;
  }
  
  function showPlaceholder(title, message) {
    const mainBody = document.querySelector(".main-body");
    mainBody.innerHTML = `
      <div class="empty-state">
        <svg class="empty-state-icon" viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg">
          <rect x="30" y="30" width="60" height="60" rx="8" stroke="#0042FF" stroke-width="2" opacity="0.2"/>
          <circle cx="60" cy="60" r="15" fill="#0042FF" opacity="0.2"/>
        </svg>
        <h3>${title}</h3>
        <p>${message}</p>
      </div>
    `;
  }
  
  function showCoursesContent() {
    const mainBody = document.querySelector(".main-body");
  
    let html = `
      <div class="courses-container">
        <div class="section-header">
          <h2>Your Learning Journey</h2>
          <p>Continue where you left off and unlock new content</p>
        </div>
        
        <div class="modules-grid">
    `;
  
    // Django template example: {% for module in modules %}
    mockModules.forEach((module) => {
      html += renderModuleCard(module);
    });
    // Django: {% endfor %}
  
    html += `
        </div>
      </div>
    `;
  
    mainBody.innerHTML = html;
  
    // Attach event listeners to month cards
    const monthCards = document.querySelectorAll(".month-card");
    monthCards.forEach((card) => {
      card.addEventListener("click", function () {
        const monthId = parseInt(this.dataset.monthId);
        openMonthModal(monthId);
      });
    });
  }
  
  function renderModuleCard(module) {
    let html = `
      <div class="module-card">
        <div class="module-header">
          <h3 class="module-title">${module.title}</h3>
          <div class="module-progress">
            <div class="progress-bar">
              <div class="progress-fill" style="width: ${module.progress}%"></div>
            </div>
            <span class="progress-text">${module.progress}%</span>
          </div>
        </div>
        
        <div class="months-grid">
    `;
  
    // Django: {% for month in module.months %}
    module.months.forEach((month) => {
      const statusClass = month.status;
      const statusText = {
        completed: "✓ Completed",
        current: "▶ Current",
        locked: "🔒 Locked",
      }[month.status];
  
      html += `
        <div class="month-card ${statusClass}" data-month-id="${month.id}">
          <div class="month-number">${month.number}</div>
          <div class="month-name">${month.name}</div>
          <span class="month-status ${statusClass}">${statusText}</span>
        </div>
      `;
    });
    // Django: {% endfor %}
  
    html += `
        </div>
      </div>
    `;
  
    return html;
  }
  
  // ========================================
  // MONTH MODAL
  // ========================================
  
  function openMonthModal(monthId) {
    // Find the month data
    let monthData = null;
    for (const module of mockModules) {
      monthData = module.months.find((m) => m.id === monthId);
      if (monthData) break;
    }
  
    if (!monthData) return;
  
    selectedMonth = monthData;
  
    const modalOverlay = document.getElementById("monthModal");
    const modalTitle = document.getElementById("modalMonthTitle");
    const lessonsContainer = document.getElementById("lessonsContainer");
  
    modalTitle.textContent = `${monthData.name} - 12 Lessons`;
  
    // Render lessons
    let lessonsHtml = '<div class="lessons-grid">';
  
    // Django: {% for lesson in month.lessons %}
    monthData.lessons.forEach((lesson) => {
      const statusClass = lesson.status;
      lessonsHtml += `
        <div class="lesson-card ${statusClass}" data-lesson-id="${lesson.id}">
          <div class="lesson-number">${lesson.order}</div>
          <div class="lesson-info">
            <div class="lesson-title">${lesson.title}</div>
            <div class="lesson-meta">${lesson.duration}</div>
          </div>
        </div>
      `;
    });
    // Django: {% endfor %}
  
    lessonsHtml += "</div>";
    lessonsContainer.innerHTML = lessonsHtml;
  
    // Show modal
    modalOverlay.classList.add("show");
  
    // Attach lesson click handlers
    const lessonCards = lessonsContainer.querySelectorAll(
      ".lesson-card:not(.locked)",
    );
    lessonCards.forEach((card) => {
      card.addEventListener("click", function () {
        const lessonId = parseInt(this.dataset.lessonId);
        openLessonModal(lessonId);
      });
    });
  }
  
  function closeMonthModal() {
    const modalOverlay = document.getElementById("monthModal");
    modalOverlay.classList.remove("show");
  }
  
  // ========================================
  // LESSON MODAL (with tabs)
  // ========================================
  
  function openLessonModal(lessonId) {
    // Find lesson data
    const lesson = selectedMonth.lessons.find((l) => l.id === lessonId);
    if (!lesson) return;
  
    selectedLesson = lesson;
  
    const modalOverlay = document.getElementById("lessonModal");
    const modalTitle = document.getElementById("modalLessonTitle");
  
    modalTitle.textContent = lesson.title;
  
    // Reset tabs
    showTab("video");
  
    // Show modal
    modalOverlay.classList.add("show");
  }
  
  function closeLessonModal() {
    const modalOverlay = document.getElementById("lessonModal");
    modalOverlay.classList.remove("show");
  }
  
  function showTab(tabName) {
    // Update tab buttons
    const tabs = document.querySelectorAll(".tab");
    tabs.forEach((tab) => {
      if (tab.dataset.tab === tabName) {
        tab.classList.add("active");
      } else {
        tab.classList.remove("active");
      }
    });
  
    // Update tab content
    const contents = document.querySelectorAll(".tab-content");
    contents.forEach((content) => {
      if (content.id === `${tabName}Tab`) {
        content.classList.add("active");
      } else {
        content.classList.remove("active");
      }
    });
  }
  
  // ========================================
  // MOBILE MENU
  // ========================================
  
  function initMobileMenu() {
    const menuBtn = document.getElementById("mobileMenuBtn");
    const sidebar = document.querySelector(".sidebar");
    const overlay = document.querySelector(".mobile-overlay");
  
    if (menuBtn) {
      menuBtn.addEventListener("click", openMobileMenu);
    }
  
    if (overlay) {
      overlay.addEventListener("click", closeMobileMenu);
    }
  }
  
  function openMobileMenu() {
    const sidebar = document.querySelector(".sidebar");
    const overlay = document.querySelector(".mobile-overlay");
  
    sidebar.classList.add("mobile-open");
    overlay.classList.add("show");
    document.body.style.overflow = "hidden";
  }
  
  function closeMobileMenu() {
    const sidebar = document.querySelector(".sidebar");
    const overlay = document.querySelector(".mobile-overlay");
  
    sidebar.classList.remove("mobile-open");
    overlay.classList.remove("show");
    document.body.style.overflow = "";
  }
  
  // ========================================
  // LOGOUT
  // ========================================
  
  function initLogout() {
    const logoutBtn = document.getElementById("logoutBtn");
    if (logoutBtn) {
      logoutBtn.addEventListener("click", function () {
        localStorage.removeItem("user");
        window.location.href = "login.html";
      });
    }
  }
  
  // ========================================
  // INITIALIZATION
  // ========================================
  
  document.addEventListener("DOMContentLoaded", function () {
    // Detect which page we're on
    if (document.getElementById("loginForm")) {
      initLogin();
    } else if (document.querySelector(".dashboard")) {
      initDashboard();
    }
  
    // Global modal close handlers
    const modalCloseButtons = document.querySelectorAll(".modal-close");
    modalCloseButtons.forEach((btn) => {
      btn.addEventListener("click", function () {
        const modal = this.closest(".modal-overlay");
        if (modal) {
          modal.classList.remove("show");
        }
      });
    });
  
    // Close modals on overlay click
    const modalOverlays = document.querySelectorAll(".modal-overlay");
    modalOverlays.forEach((overlay) => {
      overlay.addEventListener("click", function (e) {
        if (e.target === this) {
          this.classList.remove("show");
        }
      });
    });
  
    // Tab switching
    const tabs = document.querySelectorAll(".tab");
    tabs.forEach((tab) => {
      tab.addEventListener("click", function () {
        const tabName = this.dataset.tab;
        showTab(tabName);
      });
    });
  });
  
  // ========================================
  // DJANGO INTEGRATION NOTES
  // ========================================
  
  /*
  DJANGO TEMPLATE INTEGRATION:
  
  1. USER DATA:
     Replace mockUser with Django context:
     {{ user.name }}
     {{ user.email }}
     {{ user.get_avatar }}
  
  2. MODULES DATA:
     Replace mockModules with Django loop:
     {% for module in modules %}
       ... module.title, module.progress, etc.
     {% endfor %}
  
  3. MONTHS LOOP:
     {% for month in module.months %}
       ... month.number, month.name, month.status
     {% endfor %}
  
  4. LESSONS LOOP:
     {% for lesson in month.lessons %}
       ... lesson.order, lesson.title, lesson.status
     {% endfor %}
  
  5. AUTHENTICATION:
     Replace localStorage.setItem/getItem with Django session:
     - Login: form POST to {% url 'login' %}
     - Logout: POST to {% url 'logout' %}
     - Check auth: {% if user.is_authenticated %}
  
  6. NAVIGATION:
     Update href attributes:
     <a href="{% url 'courses' %}">Courses</a>
  
  7. FORM HANDLING:
     Add CSRF token:
     <form method="post">
       {% csrf_token %}
       ...
     </form>
  
  8. STATIC FILES:
     {% load static %}
     <link rel="stylesheet" href="{% static 'css/styles.css' %}">
     <script src="{% static 'js/app.js' %}"></script>
  */