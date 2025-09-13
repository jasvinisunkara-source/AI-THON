<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CampusBot - Your AI Campus Assistant</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }

        .chat-container {
            width: 100%;
            max-width: 800px;
            height: 600px;
            background: rgba(255, 255, 255, 0.95);
            border-radius: 20px;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
            backdrop-filter: blur(10px);
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }

        .chat-header {
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            color: white;
            padding: 20px;
            text-align: center;
            position: relative;
        }

        .chat-header h1 {
            font-size: 24px;
            margin-bottom: 5px;
        }

        .chat-header p {
            opacity: 0.9;
            font-size: 14px;
        }

        .status-indicator {
            position: absolute;
            right: 20px;
            top: 50%;
            transform: translateY(-50%);
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .status-dot {
            width: 8px;
            height: 8px;
            background: #4ade80;
            border-radius: 50%;
            animation: pulse 2s infinite;
        }

        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }

        .chat-messages {
            flex: 1;
            padding: 20px;
            overflow-y: auto;
            scroll-behavior: smooth;
        }

        .message {
            margin-bottom: 15px;
            display: flex;
            align-items: flex-start;
            gap: 10px;
        }

        .message.user {
            flex-direction: row-reverse;
        }

        .message-avatar {
            width: 35px;
            height: 35px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            font-size: 14px;
            flex-shrink: 0;
        }

        .user .message-avatar {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
        }

        .bot .message-avatar {
            background: linear-gradient(135deg, #4facfe, #00f2fe);
            color: white;
        }

        .message-content {
            max-width: 70%;
            padding: 12px 16px;
            border-radius: 18px;
            position: relative;
            line-height: 1.4;
        }

        .user .message-content {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            border-bottom-right-radius: 6px;
        }

        .bot .message-content {
            background: #f1f5f9;
            color: #334155;
            border-bottom-left-radius: 6px;
        }

        .typing-indicator {
            display: none;
            gap: 4px;
            padding: 12px 16px;
        }

        .typing-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #94a3b8;
            animation: typing 1.4s infinite ease-in-out;
        }

        .typing-dot:nth-child(1) { animation-delay: -0.32s; }
        .typing-dot:nth-child(2) { animation-delay: -0.16s; }

        @keyframes typing {
            0%, 80%, 100% { transform: scale(0); opacity: 0.5; }
            40% { transform: scale(1); opacity: 1; }
        }

        .chat-input-container {
            padding: 20px;
            background: rgba(255, 255, 255, 0.9);
            border-top: 1px solid rgba(0, 0, 0, 0.1);
        }

        .chat-input-wrapper {
            display: flex;
            gap: 12px;
            align-items: flex-end;
        }

        .chat-input {
            flex: 1;
            border: 2px solid #e2e8f0;
            border-radius: 25px;
            padding: 12px 20px;
            font-size: 16px;
            outline: none;
            transition: border-color 0.3s ease;
            resize: none;
            min-height: 48px;
            max-height: 120px;
        }

        .chat-input:focus {
            border-color: #4facfe;
        }

        .send-button {
            width: 48px;
            height: 48px;
            border: none;
            border-radius: 50%;
            background: linear-gradient(135deg, #4facfe, #00f2fe);
            color: white;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            transition: transform 0.2s ease;
            flex-shrink: 0;
        }

        .send-button:hover {
            transform: scale(1.05);
        }

        .send-button:disabled {
            opacity: 0.5;
            cursor: not-allowed;
            transform: none;
        }

        .suggestions {
            display: flex;
            gap: 8px;
            margin-bottom: 15px;
            flex-wrap: wrap;
        }

        .suggestion-chip {
            background: rgba(79, 172, 254, 0.1);
            border: 1px solid rgba(79, 172, 254, 0.3);
            color: #0369a1;
            padding: 6px 12px;
            border-radius: 15px;
            font-size: 12px;
            cursor: pointer;
            transition: all 0.2s ease;
        }

        .suggestion-chip:hover {
            background: rgba(79, 172, 254, 0.2);
            transform: translateY(-1px);
        }

        .info-section {
            background: rgba(59, 130, 246, 0.1);
            border-left: 4px solid #3b82f6;
            padding: 12px 16px;
            margin: 10px 0;
            border-radius: 0 8px 8px 0;
        }

        .info-title {
            font-weight: bold;
            color: #1e40af;
            margin-bottom: 8px;
        }

        .info-item {
            margin-bottom: 6px;
            font-size: 14px;
        }

        .welcome-message {
            text-align: center;
            padding: 40px 20px;
            color: #64748b;
        }

        .welcome-message h2 {
            margin-bottom: 10px;
            color: #334155;
        }

        @media (max-width: 768px) {
            .chat-container {
                height: 100vh;
                border-radius: 0;
                max-width: 100vw;
            }

            .message-content {
                max-width: 85%;
            }
        }
    </style>
</head>
<body>
    <div class="chat-container">
        <div class="chat-header">
            <h1>🎓 CampusBot</h1>
            <p>Your AI-powered campus information assistant</p>
            <div class="status-indicator">
                <div class="status-dot"></div>
                <span style="font-size: 12px;">Online</span>
            </div>
        </div>

        <div class="chat-messages" id="chatMessages">
            <div class="welcome-message">
                <h2>Welcome to CampusBot! 👋</h2>
                <p>I'm here to help you with campus information including schedules, facilities, dining, library services, and administrative procedures.</p>
            </div>
            
            <div class="suggestions">
                <div class="suggestion-chip" onclick="sendSuggestion('What are the library hours?')">📚 Library Hours</div>
                <div class="suggestion-chip" onclick="sendSuggestion('Show me dining options')">🍽️ Dining Options</div>
                <div class="suggestion-chip" onclick="sendSuggestion('Where is the registrar office?')">🏢 Campus Map</div>
                <div class="suggestion-chip" onclick="sendSuggestion('How do I register for classes?')">📝 Registration</div>
            </div>
        </div>

        <div class="chat-input-container">
            <div class="chat-input-wrapper">
                <textarea 
                    id="chatInput" 
                    class="chat-input" 
                    placeholder="Ask me about campus schedules, facilities, dining, library services, or administrative procedures..."
                    rows="1"
                ></textarea>
                <button id="sendButton" class="send-button" onclick="sendMessage()">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <line x1="22" y1="2" x2="11" y2="13"></line>
                        <polygon points="22,2 15,22 11,13 2,9"></polygon>
                    </svg>
                </button>
            </div>
        </div>
    </div>

    <script>
        // Campus Database
        const campusDB = {
            schedules: {
                library: {
                    name: "University Library",
                    hours: {
                        "Monday-Thursday": "7:00 AM - 2:00 AM",
                        "Friday": "7:00 AM - 8:00 PM",
                        "Saturday": "10:00 AM - 8:00 PM",
                        "Sunday": "10:00 AM - 2:00 AM"
                    },
                    specialHours: "Extended hours during finals week (24/7)"
                },
                dining: {
                    mainDining: {
                        name: "Central Dining Hall",
                        breakfast: "7:00 AM - 10:00 AM",
                        lunch: "11:00 AM - 2:00 PM",
                        dinner: "5:00 PM - 9:00 PM"
                    },
                    cafes: [
                        { name: "Student Union Cafe", hours: "7:00 AM - 8:00 PM" },
                        { name: "Library Cafe", hours: "8:00 AM - 6:00 PM" },
                        { name: "Engineering Cafe", hours: "7:30 AM - 5:00 PM" }
                    ]
                },
                offices: {
                    registrar: "Monday-Friday: 8:00 AM - 5:00 PM",
                    admissions: "Monday-Friday: 8:00 AM - 4:30 PM",
                    financial_aid: "Monday-Friday: 8:00 AM - 5:00 PM",
                    bursar: "Monday-Friday: 9:00 AM - 4:00 PM"
                }
            },
            facilities: {
                academic: [
                    { name: "Main Library", location: "Campus Center", features: ["Study rooms", "Computer lab", "Printing services", "Research assistance"] },
                    { name: "Science Laboratory Complex", location: "North Campus", features: ["Chemistry labs", "Physics labs", "Biology labs", "Research facilities"] },
                    { name: "Computer Science Building", location: "Tech Quad", features: ["Programming labs", "Server room", "Collaborative spaces", "3D printing"] },
                    { name: "Engineering Hall", location: "Engineering Quad", features: ["Design studios", "Workshop", "CAD lab", "Testing facilities"] }
                ],
                recreational: [
                    { name: "Student Recreation Center", location: "South Campus", features: ["Gym", "Pool", "Basketball courts", "Fitness classes"] },
                    { name: "Student Union", location: "Campus Center", features: ["Dining options", "Meeting rooms", "Event spaces", "Bookstore"] },
                    { name: "Outdoor Recreation Area", location: "West Campus", features: ["Tennis courts", "Soccer fields", "Walking trails", "Picnic areas"] }
                ]
            },
            dining: {
                diningHalls: [
                    { 
                        name: "Central Dining Hall", 
                        location: "Campus Center",
                        cuisine: ["American", "International", "Vegetarian", "Vegan"],
                        mealPlans: true,
                        features: ["All-you-can-eat", "Late night hours", "Special dietary accommodations"]
                    },
                    { 
                        name: "East Campus Dining", 
                        location: "East Residential Area",
                        cuisine: ["Comfort food", "Healthy options", "Grab-and-go"],
                        mealPlans: true,
                        features: ["Quick service", "Outdoor seating", "Catering services"]
                    }
                ],
                restaurants: [
                    { name: "Pizza Corner", type: "Italian", location: "Student Union" },
                    { name: "Asian Express", type: "Asian Fusion", location: "Food Court" },
                    { name: "Sandwich Shop", type: "Deli", location: "Library" },
                    { name: "Coffee Roasters", type: "Coffee & Pastries", location: "Multiple locations" }
                ]
            },
            library: {
                services: [
                    "Book borrowing and returns",
                    "Research assistance and consultations",
                    "Computer and printer access",
                    "Study room reservations",
                    "Interlibrary loan services",
                    "Digital resources and databases",
                    "Group study spaces",
                    "Quiet study areas"
                ],
                resources: [
                    "Over 500,000 books and journals",
                    "Digital archives and special collections",
                    "Online databases and e-journals",
                    "Multimedia resources",
                    "Course reserves",
                    "Thesis and dissertation collection"
                ],
                policies: {
                    borrowing: "Students can borrow up to 20 books for 3 weeks",
                    renewals: "Books can be renewed up to 3 times if not requested by others",
                    fines: "$0.25 per day for overdue books",
                    reservations: "Study rooms can be reserved up to 7 days in advance"
                }
            },
            administrative: {
                registration: {
                    process: [
                        "Meet with academic advisor",
                        "Check prerequisites for desired courses",
                        "Log into student portal",
                        "Search and select courses",
                        "Verify schedule for conflicts",
                        "Submit registration",
                        "Pay tuition and fees"
                    ],
                    deadlines: {
                        "Early Registration": "April 15 (Fall), November 15 (Spring)",
                        "Regular Registration": "August 20 (Fall), January 15 (Spring)",
                        "Late Registration": "First week of semester with $50 fee",
                        "Drop/Add Period": "First two weeks of semester"
                    }
                },
                procedures: {
                    transcripts: {
                        official: "Request through Registrar's Office, $10 fee per copy",
                        unofficial: "Available through student portal at no charge"
                    },
                    graduation: {
                        application: "Submit graduation application by March 1 (Spring), October 1 (Fall)",
                        requirements: "Complete all degree requirements with minimum 2.0 GPA"
                    },
                    withdrawal: {
                        course: "Drop before deadline through student portal",
                        semester: "Complete withdrawal form at Registrar's Office",
                        medical: "Medical withdrawal requires documentation from healthcare provider"
                    }
                }
            }
        };

        // AI Chatbot Logic
        class CampusBot {
            constructor() {
                this.chatMessages = document.getElementById('chatMessages');
                this.chatInput = document.getElementById('chatInput');
                this.sendButton = document.getElementById('sendButton');
                this.setupEventListeners();
            }

            setupEventListeners() {
                this.chatInput.addEventListener('keypress', (e) => {
                    if (e.key === 'Enter' && !e.shiftKey) {
                        e.preventDefault();
                        this.sendMessage();
                    }
                });

                this.chatInput.addEventListener('input', () => {
                    this.adjustTextareaHeight();
                });
            }

            adjustTextareaHeight() {
                this.chatInput.style.height = 'auto';
                this.chatInput.style.height = Math.min(this.chatInput.scrollHeight, 120) + 'px';
            }

            addMessage(content, isUser = false) {
                const messageDiv = document.createElement('div');
                messageDiv.className = `message ${isUser ? 'user' : 'bot'}`;
                
                const avatar = document.createElement('div');
                avatar.className = 'message-avatar';
                avatar.textContent = isUser ? 'U' : '🤖';
                
                const messageContent = document.createElement('div');
                messageContent.className = 'message-content';
                messageContent.innerHTML = content;
                
                messageDiv.appendChild(avatar);
                messageDiv.appendChild(messageContent);
                
                this.chatMessages.appendChild(messageDiv);
                this.scrollToBottom();
            }

            showTyping() {
                const typingDiv = document.createElement('div');
                typingDiv.className = 'message bot';
                typingDiv.innerHTML = `
                    <div class="message-avatar">🤖</div>
                    <div class="message-content typing-indicator" style="display: flex;">
                        <div class="typing-dot"></div>
                        <div class="typing-dot"></div>
                        <div class="typing-dot"></div>
                    </div>
                `;
                this.chatMessages.appendChild(typingDiv);
                this.scrollToBottom();
                return typingDiv;
            }

            removeTyping(typingElement) {
                if (typingElement && typingElement.parentNode) {
                    typingElement.parentNode.removeChild(typingElement);
                }
            }

            scrollToBottom() {
                this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
            }

            sendMessage() {
                const message = this.chatInput.value.trim();
                if (!message) return;

                this.addMessage(message, true);
                this.chatInput.value = '';
                this.adjustTextareaHeight();
                
                const typingElement = this.showTyping();
                
                setTimeout(() => {
                    this.removeTyping(typingElement);
                    const response = this.processQuery(message);
                    this.addMessage(response);
                }, 1000 + Math.random() * 1000);
            }

            processQuery(query) {
                const lowerQuery = query.toLowerCase();
                
                // Library queries
                if (this.matchesKeywords(lowerQuery, ['library', 'books', 'study', 'research'])) {
                    return this.getLibraryInfo(lowerQuery);
                }
                
                // Dining queries
                if (this.matchesKeywords(lowerQuery, ['dining', 'food', 'eat', 'restaurant', 'meal'])) {
                    return this.getDiningInfo(lowerQuery);
                }
                
                // Schedule queries
                if (this.matchesKeywords(lowerQuery, ['hours', 'schedule', 'time', 'open', 'close'])) {
                    return this.getScheduleInfo(lowerQuery);
                }
                
                // Facility queries
                if (this.matchesKeywords(lowerQuery, ['facility', 'building', 'location', 'where', 'map'])) {
                    return this.getFacilityInfo(lowerQuery);
                }
                
                // Administrative queries
                if (this.matchesKeywords(lowerQuery, ['register', 'registration', 'enroll', 'transcript', 'graduation', 'withdraw'])) {
                    return this.getAdministrativeInfo(lowerQuery);
                }
                
                // General help
                if (this.matchesKeywords(lowerQuery, ['help', 'what', 'how', 'can you'])) {
                    return this.getHelpInfo();
                }
                
                return this.getDefaultResponse();
            }

            matchesKeywords(query, keywords) {
                return keywords.some(keyword => query.includes(keyword));
            }

            getLibraryInfo(query) {
                const lib = campusDB.schedules.library;
                const services = campusDB.library.services;
                const resources = campusDB.library.resources;
                
                if (query.includes('hours') || query.includes('time')) {
                    return `
                        <div class="info-section">
                            <div class="info-title">📚 University Library Hours</div>
                            <div class="info-item"><strong>Monday-Thursday:</strong> ${lib.hours['Monday-Thursday']}</div>
                            <div class="info-item"><strong>Friday:</strong> ${lib.hours.Friday}</div>
                            <div class="info-item"><strong>Saturday:</strong> ${lib.hours.Saturday}</div>
                            <div class="info-item"><strong>Sunday:</strong> ${lib.hours.Sunday}</div>
                            <div class="info-item"><em>${lib.specialHours}</em></div>
                        </div>
                    `;
                }
                
                if (query.includes('service') || query.includes('what')) {
                    const servicesList = services.map(service => `<div class="info-item">• ${service}</div>`).join('');
                    return `
                        <div class="info-section">
                            <div class="info-title">📚 Library Services</div>
                            ${servicesList}
                        </div>
                        Need specific help with any of these services? Just ask!
                    `;
                }
                
                if (query.includes('book') || query.includes('borrow')) {
                    const policies = campusDB.library.policies;
                    return `
                        <div class="info-section">
                            <div class="info-title">📖 Borrowing Information</div>
                            <div class="info-item"><strong>Borrowing Limit:</strong> ${policies.borrowing}</div>
                            <div class="info-item"><strong>Renewals:</strong> ${policies.renewals}</div>
                            <div class="info-item"><strong>Late Fees:</strong> ${policies.fines}</div>
                        </div>
                    `;
                }
                
                return `Our library offers comprehensive services including book borrowing, research assistance, study spaces, and digital resources. The library is open with extended hours and provides access to over 500,000 books and journals. Would you like specific information about hours, services, or borrowing policies?`;
            }

            getDiningInfo(query) {
                const dining = campusDB.dining;
                const schedule = campusDB.schedules.dining;
                
                if (query.includes('hours') || query.includes('time')) {
                    return `
                        <div class="info-section">
                            <div class="info-title">🍽️ Dining Hours</div>
                            <div class="info-item"><strong>${schedule.mainDining.name}:</strong></div>
                            <div class="info-item">• Breakfast: ${schedule.mainDining.breakfast}</div>
                            <div class="info-item">• Lunch: ${schedule.mainDining.lunch}</div>
                            <div class="info-item">• Dinner: ${schedule.mainDining.dinner}</div>
                        </div>
                        <div class="info-section">
                            <div class="info-title">☕ Campus Cafes</div>
                            ${schedule.cafes.map(cafe => `<div class="info-item">• <strong>${cafe.name}:</strong> ${cafe.hours}</div>`).join('')}
                        </div>
                    `;
                }
                
                if (query.includes('options') || query.includes('restaurant') || query.includes('where')) {
                    const halls = dining.diningHalls.map(hall => `
                        <div class="info-item">
                            <strong>${hall.name}</strong> - ${hall.location}<br>
                            Cuisine: ${hall.cuisine.join(', ')}<br>
                            Features: ${hall.features.join(', ')}
                        </div>
                    `).join('');
                    
                    const restaurants = dining.restaurants.map(rest => 
                        `<div class="info-item">• <strong>${rest.name}</strong> (${rest.type}) - ${rest.location}</div>`
                    ).join('');
                    
                    return `
                        <div class="info-section">
                            <div class="info-title">🏢 Dining Halls</div>
                            ${halls}
                        </div>
                        <div class="info-section">
                            <div class="info-title">🍕 Campus Restaurants</div>
                            ${restaurants}
                        </div>
                    `;
                }
                
                return `Our campus offers diverse dining options including two main dining halls with meal plans, several cafes, and specialty restaurants. We accommodate various dietary needs including vegetarian, vegan, and special dietary requirements. Would you like information about specific locations, hours, or meal plan options?`;
            }

            getScheduleInfo(query) {
                if (query.includes('library')) {
                    return this.getLibraryInfo(query);
                }
                
                if (query.includes('dining') || query.includes('food')) {
                    return this.getDiningInfo(query);
                }
                
                if (query.includes('office') || query.includes('admin')) {
                    const offices = campusDB.schedules.offices;
                    const officeList = Object.entries(offices).map(([office, hours]) => 
                        `<div class="info-item">• <strong>${office.charAt(0).toUpperCase() + office.slice(1).replace('_', ' ')}:</strong> ${hours}</div>`
                    ).join('');
                    
                    return `
                        <div class="info-section">
                            <div class="info-title">🏢 Administrative Office Hours</div>
                            ${officeList}
                        </div>
                    `;
                }
                
                return `I can provide schedule information for various campus services including library hours, dining schedules, and administrative office hours. What specific schedule information are you looking for?`;
            }

            getFacilityInfo(query) {
                const facilities = campusDB.facilities;
                
                if (query.includes('academic') || query.includes('study') || query.includes('lab')) {
                    const academicList = facilities.academic.map(facility => `
                        <div class="info-item">
                            <strong>${facility.name}</strong> - ${facility.location}<br>
                            Features: ${facility.features.join(', ')}
                        </div>
                    `).join('');
                    
                    return `
                        <div class="info-section">
                            <div class="info-title">🎓 Academic Facilities</div>
                            ${academicList}
                        </div>
                    `;
                }
                
                if (query.includes('recreation') || query.includes('gym') || query.includes('sport')) {
                    const recList = facilities.recreational.map(facility => `
                        <div class="info-item">
                            <strong>${facility.name}</strong> - ${facility.location}<br>
                            Features: ${facility.features.join(', ')}
                        </div>
                    `).join('');
                    
                    return `
                        <div class="info-section">
                            <div class="info-title">🏃 Recreational Facilities</div>
                            ${recList}
                        </div>
                    `;
                }
                
                if (query.includes('registrar') || query.includes('office')) {
                    return `The Registrar's Office is located in the Administration Building, Room 101. Office hours are Monday-Friday: 8:00 AM - 5:00 PM. You can also access many services online through the student portal.`;
                }
                
                return `Our campus features state-of-the-art academic facilities, recreational centers, and administrative buildings. I can help you find specific locations and learn about available amenities. What type of facility are you looking for?`;
            }

            getAdministrativeInfo(query) {
                const admin = campusDB.administrative;
                
                if (query.includes('register') || query.includes('registration') || query.includes('enroll')) {
                    const process = admin.registration.process.map(step => 
                        `<div class="info-item">${step}</div>`
                    ).join('');
                    
                    const deadlines = Object.entries(admin.registration.deadlines).map(([type, date]) =>
                        `<div class="info-item">• <strong>${type}:</strong> ${date}</div>`
                    ).join('');
                    
                    return `
                        <div class="info-section">
                            <div class="info-title">📝 Registration Process</div>
                            ${process}
                        </div>
                        <div class="info-section">
                            <div class="info-title">📅 Important Deadlines</div>
                            ${deadlines}
                        </div>
                    `;
                }
                
                if (query.includes('transcript')) {
                    const transcripts = admin.procedures.transcripts;
                    return `
                        <div class="info-section">
                            <div class="info-title">📜 Transcript Information</div>
                            <div class="info-item"><strong>Official Transcripts:</strong> ${transcripts.official}</div>
                            <div class="info-item"><strong>Unofficial Transcripts:</strong> ${transcripts.unofficial}</div>
                        </div>
                    `;
                }
                
                if (query.includes('graduation') || query.includes('graduate')) {
                    const grad = admin.procedures.graduation;
                    return `
                        <div class="info-section">
                            <div class="info-title">🎓 Graduation Information</div>
                            <div class="info-item"><strong>Application Deadline:</strong> ${grad.application}</div>
                            <div class="info-item"><strong>Requirements:</strong> ${grad.requirements}</div>
                        </div>
                    `;
                }
                
                if (query.includes('withdraw') || query.includes('drop')) {
                    const withdrawal = admin.procedures.withdrawal;
                    return `
                        <div class="info-section">
                            <div class="info-title">❌ Withdrawal Procedures</div>
                            <div class="info-item"><strong>Course Withdrawal:</strong> ${withdrawal.course}</div>
                            <div class="info-item"><strong>Semester Withdrawal:</strong> ${withdrawal.semester}</div>
                            <div class="info-item"><strong>Medical Withdrawal:</strong> ${withdrawal.medical}</div>
                        </div>
                    `;
                }
                
                return `I can help you with various administrative procedures including course registration, transcript requests, graduation applications, and withdrawal procedures. Most services are available through the student portal or at the Registrar's Office. What specific administrative information do you need?`;
            }

            getHelpInfo() {
                return `
                    <div class="info-section">
                        <div class="info-title">🤖 How I Can Help You</div>
                        <div class="info-item">📚 <strong>Library Services:</strong> Hours, borrowing policies, study spaces, research assistance</div>
                        <div class="info-item">🍽️ <strong>Dining Information:</strong> Meal plans, restaurant locations, dining hall hours</div>
                        <div class="info-item">🏢 <strong>Campus Facilities:</strong> Building locations, amenities, academic and recreational spaces</div>
                        <div class="info-item">⏰ <strong>Schedules:</strong> Operating hours for various campus services</div>
                        <div class="info-item">📝 <strong>Administrative Procedures:</strong> Registration, transcripts, graduation, withdrawals</div>
                    </div>
                    Just ask me questions like "What are the library hours?" or "How do I register for classes?" and I'll provide detailed information!
                `;
            }

            getDefaultResponse() {
                const responses = [
                    "I'd be happy to help you with campus information! You can ask me about library services, dining options, facility locations, schedules, or administrative procedures.",
                    "I'm here to assist with campus-related questions. Try asking about library hours, dining halls, building locations, or registration procedures.",
                    "I can provide information about various campus service