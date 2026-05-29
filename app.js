// ============================================================
// ACCA F2 / MA - Management Accounting Study Dashboard
// ============================================================

// === SYLLABUS DATA (ACCA Official Study Hub) ===
const SYLLABUS = {
    sections: [
        {
            id: 'A',
            title: 'Boshqaruv hisobining mohiyati va maqsadi',
            titleEn: 'The Nature and Purpose of Management Accounting',
            weight: '5%',
            color: 'a',
            chapters: [1]
        },
        {
            id: 'B',
            title: 'Xarajatlarni hisoblash',
            titleEn: 'Cost Accounting',
            weight: '30%',
            color: 'b',
            chapters: [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
        },
        {
            id: 'C',
            title: 'Rejalashtirish va byudjetlashtirish',
            titleEn: 'Budgeting',
            weight: '15%',
            color: 'c',
            chapters: [12, 13, 14]
        },
        {
            id: 'D',
            title: 'Standart xarajatlar va nazorat',
            titleEn: 'Standard Costing and Control',
            weight: '15%',
            color: 'd',
            chapters: [15]
        },
        {
            id: 'E',
            title: 'Samaradorlikni baholash',
            titleEn: 'Performance Measurement',
            weight: '20%',
            color: 'e',
            chapters: [16, 17]
        }
    ],
    chapters: [
        {
            id: 1,
            title: 'Boshqaruv hisobi asoslari',
            titleEn: 'Accounting for Management',
            section: 'A',
            topics: [
                'Moliyaviy va boshqaruv hisobi farqlari',
                'Boshqaruv hisobining maqsadi',
                'Xarajat markazi, foyda markazi, investitsiya markazi',
                'Ma\'lumot va axborot tushunchalari',
                'Boshqaruv hisobchisining roli'
            ]
        },
        {
            id: 2,
            title: 'Ma\'lumot manbalari',
            titleEn: 'Sources of Data',
            section: 'B',
            topics: [
                'Birlamchi va ikkilamchi ma\'lumotlar',
                'Namuna olish usullari (Sampling)',
                'Ma\'lumot to\'plash usullari',
                'Big data tushunchasi'
            ]
        },
        {
            id: 3,
            title: 'Axborotni taqdim etish',
            titleEn: 'Presenting Information',
            section: 'B',
            topics: [
                'Jadvallar va grafiklar',
                'Diagrammalar turlari',
                'Spreadsheetlar bilan ishlash',
                'Indeks raqamlar'
            ]
        },
        {
            id: 4,
            title: 'Xarajatlar tasnifi',
            titleEn: 'Cost Classification',
            section: 'B',
            topics: [
                'Xarajat turlari: to\'g\'ridan-to\'g\'ri va bilvosita',
                'O\'zgaruvchan va doimiy xarajatlar',
                'Ishlab chiqarish va davriy xarajatlar',
                'Xarajat xulq-atvori (Cost behaviour)',
                'High-low method'
            ]
        },
        {
            id: 5,
            title: 'Materiallar hisobi',
            titleEn: 'Accounting for Materials',
            section: 'B',
            topics: [
                'Inventar nazorati tizimlari',
                'EOQ (Economic Order Quantity)',
                'Qayta buyurtma darajasi',
                'FIFO, LIFO, AVCO usullari',
                'Materiallar sarfi hisobi'
            ]
        },
        {
            id: 6,
            title: 'Mehnat xarajatlari hisobi',
            titleEn: 'Accounting for Labour',
            section: 'B',
            topics: [
                'To\'g\'ridan-to\'g\'ri va bilvosita mehnat',
                'Ish haqi hisoblash usullari',
                'Vaqtga asoslangan to\'lov',
                'Parcha ishga to\'lov',
                'Bonus tizimlari',
                'Mehnat samaradorligi va aylanma'
            ]
        },
        {
            id: 7,
            title: 'Ustama xarajatlar',
            titleEn: 'Accounting for Overheads',
            section: 'B',
            topics: [
                'Ustama xarajatlarni taqsimlash',
                'Allocation va apportionment',
                'Qayta taqsimlash usullari',
                'Absorption rate hisoblash',
                'Over va under absorption',
                'Activity-Based Costing (ABC)'
            ]
        },
        {
            id: 8,
            title: 'Absorption va Marginal Costing',
            titleEn: 'Absorption and Marginal Costing',
            section: 'B',
            topics: [
                'To\'liq tannarx usuli (Absorption)',
                'Marjinal tannarx usuli (Marginal)',
                'Foyda farqlari tushuntirish',
                'Zaxira o\'zgarishi ta\'siri',
                'Qaror qabul qilishda qo\'llanishi'
            ]
        },
        {
            id: 9,
            title: 'Buyurtma, partiya va jarayon hisobi',
            titleEn: 'Job, Batch and Process Costing',
            section: 'B',
            topics: [
                'Job costing - buyurtma hisobi',
                'Batch costing - partiya hisobi',
                'Process costing - jarayon hisobi',
                'Normal va abnormal loss',
                'Ekvivalent birliklar',
                'Qo\'shimcha mahsulot (by-product)',
                'Birgalikdagi mahsulotlar (joint products)'
            ]
        },
        {
            id: 10,
            title: 'Xizmat ko\'rsatish hisobi',
            titleEn: 'Service and Operation Costing',
            section: 'B',
            topics: [
                'Xizmat tannarxi xususiyatlari',
                'Xizmat sohasi xarajat birliklari',
                'Transport xarajatlari',
                'Mehmonxona xarajatlari'
            ]
        },
        {
            id: 11,
            title: 'Muqobil xarajat usullari',
            titleEn: 'Alternative Costing Principles',
            section: 'B',
            topics: [
                'Life cycle costing',
                'Target costing',
                'Throughput accounting',
                'Environmental costing'
            ]
        },
        {
            id: 12,
            title: 'Statistik usullar',
            titleEn: 'Statistical Techniques',
            section: 'C',
            topics: [
                'Korrelyatsiya va regressiya',
                'Trend tahlili',
                'Time series analysis',
                'Mavsumiy o\'zgarishlar',
                'Prognozlash usullari',
                'Index numbers'
            ]
        },
        {
            id: 13,
            title: 'Byudjetlashtirish',
            titleEn: 'Budgeting',
            section: 'C',
            topics: [
                'Byudjet maqsadlari',
                'Byudjet turlari (fixed, flexible, zero-based)',
                'Asosiy byudjet omili (principal budget factor)',
                'Byudjet tayyorlash tartibi',
                'Naqd pul byudjeti',
                'Incremental va zero-based budgeting',
                'Rolling budgets',
                'Behavioural aspects'
            ]
        },
        {
            id: 14,
            title: 'Kapital byudjetlashtirish',
            titleEn: 'Capital Budgeting',
            section: 'C',
            topics: [
                'Investitsiya loyihalarini baholash',
                'Payback period',
                'ARR (Accounting Rate of Return)',
                'NPV (Net Present Value)',
                'IRR (Internal Rate of Return)',
                'Pulning vaqt qiymati'
            ]
        },
        {
            id: 15,
            title: 'Standart xarajatlar va og\'ishlar tahlili',
            titleEn: 'Standard Costing and Variance Analysis',
            section: 'D',
            topics: [
                'Standart xarajat tushunchasi',
                'Material og\'ishlari (price & usage)',
                'Mehnat og\'ishlari (rate & efficiency)',
                'O\'zgaruvchan ustama og\'ishlari',
                'Doimiy ustama og\'ishlari',
                'Sotuv og\'ishlari',
                'Og\'ishlarni tushuntirish',
                'Operating statement'
            ]
        },
        {
            id: 16,
            title: 'Samaradorlik o\'lchash usullari',
            titleEn: 'Performance Measurement Techniques',
            section: 'E',
            topics: [
                'Moliyaviy samaradorlik ko\'rsatkichlari',
                'Rentabellik koeffitsientlari',
                'Likvidlik koeffitsientlari',
                'Samaradorlik koeffitsientlari',
                'Nomoliyaviy ko\'rsatkichlar',
                'Balanced Scorecard',
                'Benchmarking'
            ]
        },
        {
            id: 17,
            title: 'Maxsus holatlarda samaradorlik',
            titleEn: 'Performance Measurement in Specific Situations',
            section: 'E',
            topics: [
                'Xizmat sektorida samaradorlik',
                'Notijorat tashkilotlarda samaradorlik',
                'Transfer narxlash (Transfer pricing)',
                'Divisional performance',
                'ROI va RI',
                'Funksiyalararo samaradorlik'
            ]
        }
    ]
};

// === STATE MANAGEMENT ===
const STORAGE_KEY = 'acca_f2_dashboard';

function getDefaultState() {
    return {
        topics: {}, // { "chapterId-topicIndex": true/false }
        studyTime: 0, // total seconds
        chapterTime: {}, // { chapterId: seconds }
        examDate: '',
        dailyGoal: 2,
        streak: 0,
        lastStudyDate: '',
        notes: [],
        practiceScores: [],
        weeklyDone: {} // { "YYYY-MM-DD": true }
    };
}

function loadState() {
    try {
        const saved = localStorage.getItem(STORAGE_KEY);
        if (saved) {
            return { ...getDefaultState(), ...JSON.parse(saved) };
        }
    } catch (e) {
        console.error('State yuklashda xato:', e);
    }
    return getDefaultState();
}

function saveState() {
    try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch (e) {
        console.error('State saqlashda xato:', e);
    }
}

let state = loadState();

// === TIMER ===
let timerInterval = null;
let timerRunning = false;
let timerSeconds = 0;

function startTimer() {
    if (timerRunning) return;
    timerRunning = true;
    document.getElementById('timerStart').disabled = true;
    document.getElementById('timerPause').disabled = false;

    timerInterval = setInterval(() => {
        timerSeconds++;
        state.studyTime++;
        
        // Track per chapter
        const select = document.getElementById('timerChapterSelect');
        if (select.value) {
            const chId = parseInt(select.value);
            state.chapterTime[chId] = (state.chapterTime[chId] || 0) + 1;
        }
        
        updateTimerDisplay();
        
        // Save every 30 seconds
        if (timerSeconds % 30 === 0) {
            saveState();
            updateStats();
        }
    }, 1000);
}

function pauseTimer() {
    timerRunning = false;
    clearInterval(timerInterval);
    document.getElementById('timerStart').disabled = false;
    document.getElementById('timerPause').disabled = true;
    saveState();
    updateStats();
    updateStreak();
}

function resetTimer() {
    pauseTimer();
    timerSeconds = 0;
    updateTimerDisplay();
}

function updateTimerDisplay() {
    const h = Math.floor(timerSeconds / 3600);
    const m = Math.floor((timerSeconds % 3600) / 60);
    const s = timerSeconds % 60;
    document.getElementById('timerDisplay').textContent = 
        `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
}

// === STREAK TRACKING ===
function updateStreak() {
    const today = new Date().toISOString().split('T')[0];
    
    if (state.studyTime > 0 && state.lastStudyDate !== today) {
        const yesterday = new Date(Date.now() - 86400000).toISOString().split('T')[0];
        
        if (state.lastStudyDate === yesterday) {
            state.streak++;
        } else if (state.lastStudyDate !== today) {
            state.streak = 1;
        }
        state.lastStudyDate = today;
        state.weeklyDone[today] = true;
        saveState();
    }
    
    document.getElementById('streakCount').textContent = state.streak;
}

// === RENDER FUNCTIONS ===
function renderSections() {
    const grid = document.getElementById('sectionsGrid');
    grid.innerHTML = SYLLABUS.sections.map(section => {
        const progress = calculateSectionProgress(section);
        return `
            <div class="section-card section-${section.color}">
                <div class="section-header">
                    <span class="section-label">Bo'lim ${section.id}</span>
                    <span class="section-weight">${section.weight}</span>
                </div>
                <h4>${section.title}</h4>
                <p style="font-size:0.8rem;color:var(--text-muted);margin-bottom:8px;">${section.titleEn}</p>
                <div class="section-progress">
                    <div class="section-progress-fill" style="width:${progress}%"></div>
                </div>
                <span class="section-percent">${progress}%</span>
            </div>
        `;
    }).join('');
}

function calculateSectionProgress(section) {
    let total = 0;
    let done = 0;
    section.chapters.forEach(chId => {
        const chapter = SYLLABUS.chapters.find(c => c.id === chId);
        if (chapter) {
            total += chapter.topics.length;
            chapter.topics.forEach((_, idx) => {
                if (state.topics[`${chId}-${idx}`]) done++;
            });
        }
    });
    return total === 0 ? 0 : Math.round((done / total) * 100);
}

function getChapterStatus(chapter) {
    const total = chapter.topics.length;
    let done = 0;
    chapter.topics.forEach((_, idx) => {
        if (state.topics[`${chapter.id}-${idx}`]) done++;
    });
    
    if (done === 0) return 'not-started';
    if (done === total) return 'completed';
    return 'in-progress';
}

function getChapterProgress(chapter) {
    const total = chapter.topics.length;
    let done = 0;
    chapter.topics.forEach((_, idx) => {
        if (state.topics[`${chapter.id}-${idx}`]) done++;
    });
    return Math.round((done / total) * 100);
}

function renderChapters(filter = 'all') {
    const list = document.getElementById('chaptersList');
    const filtered = SYLLABUS.chapters.filter(ch => {
        if (filter === 'all') return true;
        return getChapterStatus(ch) === filter;
    });

    list.innerHTML = filtered.map(chapter => {
        const status = getChapterStatus(chapter);
        const progress = getChapterProgress(chapter);
        const statusLabels = {
            'not-started': 'Boshlanmagan',
            'in-progress': 'Jarayonda',
            'completed': 'Tugallangan ✓'
        };

        return `
            <div class="chapter-card ${status}" data-chapter="${chapter.id}">
                <div class="chapter-top">
                    <span class="chapter-number">Bob ${chapter.id} • Bo'lim ${chapter.section}</span>
                    <span class="chapter-status status-${status}">${statusLabels[status]}</span>
                </div>
                <div class="chapter-title">${chapter.title}</div>
                <p style="font-size:0.8rem;color:var(--text-muted);margin-bottom:8px;">${chapter.titleEn}</p>
                <div class="chapter-topics">
                    ${chapter.topics.map((topic, idx) => {
                        const key = `${chapter.id}-${idx}`;
                        const checked = state.topics[key] ? 'checked' : '';
                        const doneClass = state.topics[key] ? 'done' : '';
                        return `
                            <div class="topic-item ${doneClass}">
                                <input type="checkbox" ${checked} 
                                    onchange="toggleTopic('${key}', this.checked)">
                                <span>${topic}</span>
                            </div>
                        `;
                    }).join('')}
                </div>
                <div class="chapter-progress">
                    <div class="chapter-progress-fill" style="width:${progress}%"></div>
                </div>
                <div class="chapter-actions">
                    <button class="btn btn-secondary" onclick="markAllTopics(${chapter.id}, true)">✓ Hammasini belgilash</button>
                    <button class="btn btn-secondary" onclick="markAllTopics(${chapter.id}, false)">✗ Tozalash</button>
                </div>
            </div>
        `;
    }).join('');
}

function renderWeeklyPlan() {
    const grid = document.getElementById('weekGrid');
    const today = new Date();
    const dayNames = ['Yak', 'Dush', 'Sesh', 'Chor', 'Pay', 'Jum', 'Shan'];
    
    // Get Monday of this week
    const monday = new Date(today);
    monday.setDate(today.getDate() - ((today.getDay() + 6) % 7));
    
    let html = '';
    for (let i = 0; i < 7; i++) {
        const day = new Date(monday);
        day.setDate(monday.getDate() + i);
        const dateStr = day.toISOString().split('T')[0];
        const isToday = dateStr === today.toISOString().split('T')[0];
        const isDone = state.weeklyDone[dateStr];
        
        html += `
            <div class="day-card ${isToday ? 'today' : ''} ${isDone ? 'done' : ''}">
                <div class="day-name">${dayNames[(i + 1) % 7]}</div>
                <div class="day-date">${day.getDate()}</div>
                <div class="day-status">${isDone ? '✅' : (isToday ? '📖' : '⬜')}</div>
            </div>
        `;
    }
    grid.innerHTML = html;
}

function renderNotes() {
    const container = document.getElementById('savedNotes');
    container.innerHTML = state.notes.map((note, idx) => `
        <div class="note-item">
            <div class="note-content">
                <p>${note.text}</p>
                <span class="note-date">${note.date}</span>
            </div>
            <button class="note-delete" onclick="deleteNote(${idx})">🗑️</button>
        </div>
    `).join('');
}

function renderTimerSelect() {
    const select = document.getElementById('timerChapterSelect');
    select.innerHTML = '<option value="">-- Tanlang --</option>' + 
        SYLLABUS.chapters.map(ch => 
            `<option value="${ch.id}">Bob ${ch.id}: ${ch.title}</option>`
        ).join('');
}

// === UPDATE STATS ===
function updateStats() {
    // Overall progress
    let totalTopics = 0;
    let doneTopics = 0;
    SYLLABUS.chapters.forEach(ch => {
        totalTopics += ch.topics.length;
        ch.topics.forEach((_, idx) => {
            if (state.topics[`${ch.id}-${idx}`]) doneTopics++;
        });
    });
    
    const overallPercent = totalTopics === 0 ? 0 : Math.round((doneTopics / totalTopics) * 100);
    document.getElementById('overallPercent').textContent = `${overallPercent}%`;
    
    // Update ring
    const ring = document.getElementById('overallRing');
    const circumference = 2 * Math.PI * 42;
    const offset = circumference - (overallPercent / 100) * circumference;
    ring.style.strokeDashoffset = offset;
    
    // Completed chapters
    const completedChapters = SYLLABUS.chapters.filter(ch => getChapterStatus(ch) === 'completed').length;
    document.getElementById('completedChapters').textContent = `${completedChapters} / 17 bob tugallangan`;
    
    // Study hours
    const hours = (state.studyTime / 3600).toFixed(1);
    document.getElementById('studyHours').textContent = `${hours} soat`;
    
    // Topics completed
    document.getElementById('topicsCompleted').textContent = `${doneTopics} / ${totalTopics}`;
    
    // Practice score
    if (state.practiceScores.length > 0) {
        const avg = Math.round(state.practiceScores.reduce((a, b) => a + b, 0) / state.practiceScores.length);
        document.getElementById('practiceScore').textContent = `${avg}%`;
    }
    
    // Exam countdown
    if (state.examDate) {
        const exam = new Date(state.examDate);
        const now = new Date();
        const diff = Math.ceil((exam - now) / (1000 * 60 * 60 * 24));
        document.getElementById('daysLeft').textContent = diff > 0 ? diff : '0';
    }
}

// === EVENT HANDLERS ===
function toggleTopic(key, checked) {
    state.topics[key] = checked;
    saveState();
    updateStats();
    renderSections();
    renderChapters(currentFilter);
    updateStreak();
}

function markAllTopics(chapterId, value) {
    const chapter = SYLLABUS.chapters.find(c => c.id === chapterId);
    if (!chapter) return;
    chapter.topics.forEach((_, idx) => {
        state.topics[`${chapterId}-${idx}`] = value;
    });
    saveState();
    updateStats();
    renderSections();
    renderChapters(currentFilter);
}

function deleteNote(idx) {
    state.notes.splice(idx, 1);
    saveState();
    renderNotes();
}

let currentFilter = 'all';

// === INITIALIZATION ===
function init() {
    // Render everything
    renderSections();
    renderChapters();
    renderWeeklyPlan();
    renderNotes();
    renderTimerSelect();
    updateStats();
    updateStreak();

    // Timer controls
    document.getElementById('timerStart').addEventListener('click', startTimer);
    document.getElementById('timerPause').addEventListener('click', pauseTimer);
    document.getElementById('timerReset').addEventListener('click', resetTimer);

    // Filter buttons
    document.querySelectorAll('.filter-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            currentFilter = btn.dataset.filter;
            renderChapters(currentFilter);
        });
    });

    // Notes
    document.getElementById('saveNote').addEventListener('click', () => {
        const input = document.getElementById('notesInput');
        const text = input.value.trim();
        if (!text) return;
        state.notes.unshift({
            text,
            date: new Date().toLocaleDateString('uz-UZ', { 
                year: 'numeric', month: 'short', day: 'numeric',
                hour: '2-digit', minute: '2-digit'
            })
        });
        saveState();
        renderNotes();
        input.value = '';
    });

    // Settings
    document.getElementById('settingsBtn').addEventListener('click', () => {
        document.getElementById('settingsModal').classList.add('active');
        document.getElementById('examDate').value = state.examDate || '';
        document.getElementById('dailyGoal').value = state.dailyGoal || 2;
    });

    document.getElementById('closeSettings').addEventListener('click', () => {
        document.getElementById('settingsModal').classList.remove('active');
    });

    document.getElementById('saveSettings').addEventListener('click', () => {
        state.examDate = document.getElementById('examDate').value;
        state.dailyGoal = parseFloat(document.getElementById('dailyGoal').value) || 2;
        saveState();
        updateStats();
        document.getElementById('settingsModal').classList.remove('active');
    });

    document.getElementById('resetAllData').addEventListener('click', () => {
        if (confirm('Hamma ma\'lumotlar o\'chiriladi. Ishonchingiz komilmi?')) {
            localStorage.removeItem(STORAGE_KEY);
            state = getDefaultState();
            saveState();
            location.reload();
        }
    });

    // Close modal on overlay click
    document.getElementById('settingsModal').addEventListener('click', (e) => {
        if (e.target === document.getElementById('settingsModal')) {
            document.getElementById('settingsModal').classList.remove('active');
        }
    });

    // Set exam date from settings
    if (state.examDate) {
        updateStats();
    }

    // Auto-save before leaving
    window.addEventListener('beforeunload', () => {
        if (timerRunning) {
            pauseTimer();
        }
        saveState();
    });
}

// Start the app
document.addEventListener('DOMContentLoaded', init);
