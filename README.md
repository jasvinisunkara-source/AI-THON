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
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
            width: 100%;
            max-width: 800px;
            height: 600px;
            display: flex;
            flex-direction: column;
            overflow: hidden;
            border: 1px solid rgba(255, 255, 255, 0.2);
        }

        .chat-header {
            background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
            color: white;
            padding: 20px;
            text-align: center;
            position: relative;
        }

        .chat-header h1 {
            font-size: 24px;
            font-weight: 600;
            margin-bottom: 5px;
        }

        .chat-header p {
            opacity: 0.9;
            font-size: 14px;
        }

        .status-indicator {
            position: absolute;
            top: 20px;
            right: 20px;
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 12px;
        }

        .status-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #10b981;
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
            display: flex;
            flex-direction: column;
            gap: 15px;
        }

        .message {
            max-width: 80%;
            padding: 12px 16px;
            border-radius: 18px;
            line-height: 1.5;
            animation: slideIn 0.3s ease-out;
        }

        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .user-message {
            align-self: flex-end;
            background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
            color: white;
        }

        .bot-message {
            align-self: flex-start;
            background: #f3f4f6;
            color: #1f2937;
            border: 1px solid #e5e7eb;
        }

        .typing-indicator {
            align-self: flex-start;
            background: #f3f4f6;
            border: 1px solid #e5e7eb;
            padding: 12px 16px;
            border-radius: 18px;
            max-width: 80px;
        }

        .typing-dots {
            display: flex;
            gap: 4px;
        }

        .typing-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #9ca3af;
            animation: typing 1.4s infinite ease-in-out;
        }

        .typing-dot:nth-child(2) { animation-delay: 0.2s; }
        .typing-dot:nth-child(3) { animation-delay: 0.4s; }

        @keyframes typing {
            0%, 80%, 100% {
                transform: scale(0.8);
                opacity: 0.5;
            }
            40% {
                transform: scale(1);
                opacity: 1;
            }
        }

        .chat-input {
            padding: 20px;
            background: rgba(255, 255, 255, 0.9);
            border-top: 1px solid #e5e7eb;
        }

        .input-container {
            display: flex;
            gap: 10px;
            align-items: flex-end;
        }

        .input-field {
            flex: 1;
            padding: 12px 16px;
            border: 2px solid #e5e7eb;
            border-radius: 25px;
            font-size: 14px;
            outline: none;
            transition: all 0.3s ease;
            resize: none;
            min-height: 48px;
            max-height: 120px;
            font-family: inherit;
        }

        .input-field:focus {
            border-color: #4f46e5;
            box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.1);
        }

        .send-button {
            padding: 12px 16px;
            background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
            color: white;
            border: none;
            border-radius: 25px;
            cursor: pointer;
            transition: all 0.3s ease;
            font-weight: 500;
            min-width: 60px;
        }

        .send-button:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 20px rgba(79, 70, 229, 0.3);
        }

        .send-button:active {
            transform: translateY(0);
        }

        .send-button:disabled {
            opacity: 0.5;
            cursor: not-allowed;
            transform: none;
        }

        .quick-actions {
            display: flex;
            gap: 8px;
            margin-top: 12px;
            flex-wrap: wrap;
        }

        .quick-action {
            padding: 6px 12px;
            background: rgba(79, 70, 229, 0.1);
            color: #4f46e5;
            border: 1px solid rgba(79, 70, 229, 0.2);
            border-radius: 16px;
            font-size: 12px;
            cursor: pointer;
            transition: all 0.3s ease;
        }

        .quick-action:hover {
            background: rgba(79, 70, 229, 0.2);
            transform: translateY(-1px);
        }

        .welcome-message {
            text-align: center;
            color: #6b7280;
            padding: 40px 20px;
        }

        .welcome-message h2 {
            margin-bottom: 10px;
            color: #4f46e5;
        }

        .info-card {
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            border-radius: 12px;
            padding: 12px;
            margin: 8px 0;
        }

        .info-card h4 {
            color: #4f46e5;
            margin-bottom: 6px;
            font-size: 14px;
        }

        .info-card p {
            font-size: 13px;
            color: #64748b;
            line-height: 1.4;
        }

        @media (max-width: 768px) {
            .chat-container {
                height: 100vh;
                border-radius: 0;
                max-width: 100%;
            }
            
            body {
                padding: 0;
            }
        }
    </style>
</head>
<body>
    <div class="chat-container">
        <div class="chat-header">
            <h1>🎓 CampusBot</h1>
            <p>Your AI Campus Assistant - Ask me anything about campus life!</p>
            <div class="status-indicator">
                <div class="status-dot"></div>
                Online
            </div>
        </div>

        <div class="chat-messages" id="chatMessages">
            <div class="welcome-message">
                <h2>Welcome to CampusBot! 👋</h2>
                <p>I'm here to help you with campus information. Try asking about:</p>
                <div class="quick-actions">
                    <div class="quick-action" onclick="sendQuickMessage('What are the library hours?')">Library Hours</div>
                    <div class="quick-action" onclick="sendQuickMessage('Show me dining options')">Dining Options</div>
                    <div class="quick-action" onclick="sendQuickMessage('Where is the gym?')">Facilities</div>
                    <div class="quick-action" onclick="sendQuickMessage('How do I register for classes?')">Registration</div>
                </div>
            </div>
        </div>

        <div class="chat-input">
            <div class="input-container">
                <textarea class="input-field" id="messageInput" placeholder="Ask me about schedules, facilities, dining, library services, or admin procedures..." rows="1"></textarea>
                <button class="send-button" id="sendButton" onclick="sendMessage()">Send</button>
            </div>
            <div class="quick-actions">
                <div class="quick-action" onclick="sendQuickMessage('What time does the cafeteria open?')">Cafeteria Hours</div>
                <div class="quick-action" onclick="sendQuickMessage('Where can I study?')">Study Spaces</div>
                <div class="quick-action" onclick="sendQuickMessage('How do I pay tuition?')">Tuition Payment</div>
                <div class="quick-action" onclick="sendQuickMessage('Campus map')">Campus Map</div>
            </div>
        </div>
    </div>

    <script>
        // Campus Database
        const campusDatabase = {
            schedules: {
                academic: {
                    fall_semester: { start: "August 28", end: "December 15", finals: "December 11-15" },
                    spring_semester: { start: "January 15", end: "May 10", finals: "May 6-10" },
                    summer_session: { start: "May 20", end: "July 15" }
                },
                classes: {
                    regular: "Monday-Friday 8:00 AM - 10:00 PM",
                    saturday: "Saturday 9:00 AM - 5:00 PM",
                    sunday: "Sunday Closed"
                }
            },
            
            facilities: {
                library: {
                    name: "Central Library",
                    location: "Building A, Floor 1-4",
                    hours: {
                        weekday: "7:00 AM - 11:00 PM",
                        weekend: "9:00 AM - 9:00 PM",
                        holidays: "10:00 AM - 6:00 PM"
                    },
                    services: ["Book lending", "Study rooms", "Computer lab", "Printing", "Research assistance"],
                    floors: {
                        1: "Reception, Computer lab, Printing services",
                        2: "Silent study area, Individual desks",
                        3: "Group study rooms, Reference books",
                        4: "Special collections, Faculty research area"
                    }
                },
                gym: {
                    name: "Campus Recreation Center",
                    location: "Building D, Ground Floor",
                    hours: {
                        weekday: "5:30 AM - 11:00 PM",
                        weekend: "7:00 AM - 10:00 PM"
                    },
                    amenities: ["Weight room", "Cardio equipment", "Swimming pool", "Basketball courts", "Locker rooms"],
                    membership: "Free for students with valid ID"
                },
                computer_labs: [
                    { name: "Lab A", location: "Building B, Room 201", capacity: "30 computers", software: "Microsoft Office, Adobe Creative Suite" },
                    { name: "Lab B", location: "Building C, Room 105", capacity: "25 computers", software: "Programming tools, MATLAB" },
                    { name: "Lab C", location: "Library, Floor 1", capacity: "20 computers", software: "General computing, internet access" }
                ]
            },

            dining: {
                main_cafeteria: {
                    name: "Central Dining Hall",
                    location: "Student Center, Floor 1",
                    hours: {
                        breakfast: "7:00 AM - 10:00 AM",
                        lunch: "11:30 AM - 2:30 PM",
                        dinner: "5:00 PM - 8:00 PM"
                    },
                    meal_plans: ["Basic Plan ($1,200/semester)", "Standard Plan ($1,500/semester)", "Premium Plan ($1,800/semester)"],
                    payment: "Meal plans, campus card, cash, credit cards"
                },
                food_court: {
                    name: "Campus Food Court",
                    location: "Student Center, Floor 2",
                    hours: "10:00 AM - 9:00 PM",
                    vendors: ["Pizza Corner", "Burger Station", "Salad Bar", "Asian Express", "Coffee Bean"],
                    payment: "Campus card, cash, credit cards"
                },
                cafe: {
                    name: "Library Café",
                    location: "Library, Floor 1",
                    hours: "7:30 AM - 8:00 PM",
                    items: ["Coffee", "Sandwiches", "Pastries", "Snacks", "Light meals"]
                }
            },

            library_services: {
                borrowing: {
                    books: { duration: "3 weeks", renewals: "Up to 2 renewals", fines: "$0.25 per day" },
                    reserves: { duration: "2 hours", location: "Reserve desk" },
                    interlibrary: "Available for materials not in our collection"
                },
                study_spaces: {
                    silent_area: "Floor 2 - No talking allowed",
                    group_rooms: "Floor 3 - Bookable online, 2-hour slots",
                    collaborative: "Floor 1 - Normal conversation allowed"
                },
                technology: {
                    wifi: "CampusWiFi - Free for students",
                    printing: "$0.10 per page (B&W), $0.50 per page (Color)",
                    laptops: "Available for 4-hour checkout with student ID",
                    scanners: "Free scanning service available"
                },
                research_help: {
                    reference_desk: "Floor 1 - Walk-in help available",
                    appointments: "Schedule 1-on-1 research consultations online",
                    workshops: "Weekly sessions on research skills and citation formats"
                }
            },

            administrative: {
                registration: {
                    process: [
                        "1. Meet with academic advisor",
                        "2. Check prerequisites for desired courses",
                        "3. Log into student portal",
                        "4. Select courses from available offerings",
                        "5. Confirm schedule and pay tuition"
                    ],
                    deadlines: {
                        fall: "July 15 (early), August 20 (regular)",
                        spring: "December 1 (early), January 10 (regular)",
                        summer: "April 15"
                    },
                    add_drop: "First two weeks of semester"
                },
                financial_aid: {
                    office: "Student Services Building, Room 150",
                    hours: "Monday-Friday 8:00 AM - 5:00 PM",
                    services: ["FAFSA assistance", "Scholarship information", "Work-study programs", "Emergency grants"],
                    deadlines: { fafsa: "March 1 (priority)", scholarships: "February 15" }
                },
                tuition_payment: {
                    methods: ["Online payment portal", "Bank transfer", "Check or money order", "In-person at Bursar's Office"],
                    deadlines: {
                        fall: "August 15",
                        spring: "January 5",
                        summer: "May 15"
                    },
                    payment_plans: "Available through Bursar's Office"
                },
                transcripts: {
                    request: "Online through student portal or Registrar's Office",
                    processing: "3-5 business days",
                    fees: "Official: $10, Unofficial: Free",
                    delivery: "Email, mail, or pick-up available"
                }
            },

            contact_info: {
                main_office: { phone: "(555) 123-4567", email: "info@campus.edu", location: "Administration Building" },
                registrar: { phone: "(555) 123-4570", email: "registrar@campus.edu" },
                financial_aid: { phone: "(555) 123-4580", email: "finaid@campus.edu" },
                library: { phone: "(555) 123-4590", email: "library@campus.edu" },
                it_support: { phone: "(555) 123-4595", email: "itsupport@campus.edu" }
            }
        };

        // AI Chatbot Logic
        class CampusBot {
            constructor() {
                this.context = [];
                this.setupEventListeners();
            }

            setupEventListeners() {
                const input = document.getElementById('messageInput');
                const button = document.getElementById('sendButton');

                input.addEventListener('keydown', (e) => {
                    if (e.key === 'Enter' && !e.shiftKey) {
                        e.preventDefault();
                        this.sendMessage();
                    }
                });

                input.addEventListener('input', () => {
                    input.style.height = 'auto';
                    input.style.height = Math.min(input.scrollHeight, 120) + 'px';
                });
            }

            sendMessage() {
                const input = document.getElementById('messageInput');
                const message = input.value.trim();

                if (!message) return;

                this.addMessage(message, 'user');
                input.value = '';
                input.style.height = 'auto';

                this.showTypingIndicator();
                
                setTimeout(() => {
                    this.hideTypingIndicator();
                    const response = this.processMessage(message);
                    this.addMessage(response, 'bot');
                }, 1000 + Math.random() * 1000);
            }

            processMessage(message) {
                const lowerMessage = message.toLowerCase();
                
                // Library queries
                if (lowerMessage.includes('library')) {
                    if (lowerMessage.includes('hours')) {
                        return this.formatLibraryHours();
                    } else if (lowerMessage.includes('services') || lowerMessage.includes('what can') || lowerMessage.includes('help')) {
                        return this.formatLibraryServices();
                    } else if (lowerMessage.includes('study') || lowerMessage.includes('room')) {
                        return this.formatStudySpaces();
                    } else {
                        return this.formatLibraryInfo();
                    }
                }

                // Dining queries
                if (lowerMessage.includes('dining') || lowerMessage.includes('food') || lowerMessage.includes('cafeteria') || lowerMessage.includes('eat')) {
                    if (lowerMessage.includes('hours') || lowerMessage.includes('time')) {
                        return this.formatDiningHours();
                    } else if (lowerMessage.includes('plan') || lowerMessage.includes('cost') || lowerMessage.includes('price')) {
                        return this.formatMealPlans();
                    } else {
                        return this.formatDiningOptions();
                    }
                }

                // Facility queries
                if (lowerMessage.includes('gym') || lowerMessage.includes('recreation') || lowerMessage.includes('fitness')) {
                    return this.formatGymInfo();
                } else if (lowerMessage.includes('computer') || lowerMessage.includes('lab')) {
                    return this.formatComputerLabs();
                } else if (lowerMessage.includes('facilities') || lowerMessage.includes('buildings') || lowerMessage.includes('where')) {
                    return this.formatFacilities();
                }

                // Schedule queries
                if (lowerMessage.includes('schedule') || lowerMessage.includes('semester') || lowerMessage.includes('academic calendar')) {
                    return this.formatSchedules();
                }

                // Administrative queries
                if (lowerMessage.includes('register') || lowerMessage.includes('registration') || lowerMessage.includes('enroll')) {
                    return this.formatRegistrationInfo();
                } else if (lowerMessage.includes('tuition') || lowerMessage.includes('pay') || lowerMessage.includes('payment')) {
                    return this.formatTuitionInfo();
                } else if (lowerMessage.includes('financial aid') || lowerMessage.includes('scholarship') || lowerMessage.includes('fafsa')) {
                    return this.formatFinancialAid();
                } else if (lowerMessage.includes('transcript')) {
                    return this.formatTranscriptInfo();
                }

                // Contact queries
                if (lowerMessage.includes('contact') || lowerMessage.includes('phone') || lowerMessage.includes('email')) {
                    return this.formatContactInfo();
                }

                // Map or location queries
                if (lowerMessage.includes('map') || lowerMessage.includes('location') || lowerMessage.includes('find')) {
                    return this.formatLocationHelp();
                }

                // General greeting or help
                if (lowerMessage.includes('hello') || lowerMessage.includes('hi') || lowerMessage.includes('help')) {
                    return this.formatGeneralHelp();
                }

                // Default response with suggestions
                return this.formatDefaultResponse(message);
            }

            formatLibraryHours() {
                const lib = campusDatabase.facilities.library;
                return `📚 <strong>${lib.name} Hours:</strong><div class="info-card">
                    <h4>Regular Hours</h4>
                    <p><strong>Weekdays:</strong> ${lib.hours.weekday}<br>
                    <strong>Weekends:</strong> ${lib.hours.weekend}<br>
                    <strong>Holidays:</strong> ${lib.hours.holidays}</p>
                </div>The library is located in ${lib.location}. Need help with anything specific while you're there?`;
            }

            formatLibraryServices() {
                const services = campusDatabase.library_services;
                return `📖 <strong>Library Services Available:</strong>
                <div class="info-card">
                    <h4>Research & Study</h4>
                    <p>• Reference desk assistance<br>• Research consultations<br>• Study workshops</p>
                </div>
                <div class="info-card">
                    <h4>Technology</h4>
                    <p>• Free WiFi (CampusWiFi)<br>• Printing services<br>• Laptop checkout<br>• Scanning services</p>
                </div>
                <div class="info-card">
                    <h4>Borrowing</h4>
                    <p>• Books: 3 weeks with 2 renewals<br>• Reserves: 2 hours<br>• Interlibrary loans available</p>
                </div>`;
            }

            formatStudySpaces() {
                const spaces = campusDatabase.library_services.study_spaces;
                return `🎯 <strong>Study Spaces Available:</strong>
                <div class="info-card">
                    <h4>Silent Study Area</h4>
                    <p>${spaces.silent_area}</p>
                </div>
                <div class="info-card">
                    <h4>Group Study Rooms</h4>
                    <p>${spaces.group_rooms}</p>
                </div>
                <div class="info-card">
                    <h4>Collaborative Space</h4>
                    <p>${spaces.collaborative}</p>
                </div>
                Book group rooms online through the library website!`;
            }

            formatLibraryInfo() {
                const lib = campusDatabase.facilities.library;
                return `📚 <strong>${lib.name}</strong><br>
                📍 Location: ${lib.location}<br>
                🕐 Hours: ${lib.hours.weekday} (weekdays)<br><br>
                <strong>Floor Guide:</strong>
                ${Object.entries(lib.floors).map(([floor, desc]) => 
                    `<div class="info-card"><h4>Floor ${floor}</h4><p>${desc}</p></div>`
                ).join('')}`;
            }

            formatDiningOptions() {
                const dining = campusDatabase.dining;
                return `🍽️ <strong>Campus Dining Options:</strong>
                <div class="info-card">
                    <h4>${dining.main_cafeteria.name}</h4>
                    <p>📍 ${dining.main_cafeteria.location}<br>
                    Full meals with meal plans accepted</p>
                </div>
                <div class="info-card">
                    <h4>${dining.food_court.name}</h4>
                    <p>📍 ${dining.food_court.location}<br>
                    ${dining.food_court.vendors.join(', ')}</p>
                </div>
                <div class="info-card">
                    <h4>${dining.cafe.name}</h4>
                    <p>📍 ${dining.cafe.location}<br>
                    Quick snacks and coffee</p>
                </div>`;
            }

            formatDiningHours() {
                const dining = campusDatabase.dining;
                return `⏰ <strong>Dining Hours:</strong>
                <div class="info-card">
                    <h4>${dining.main_cafeteria.name}</h4>
                    <p>🌅 Breakfast: ${dining.main_cafeteria.hours.breakfast}<br>
                    🌞 Lunch: ${dining.main_cafeteria.hours.lunch}<br>
                    🌙 Dinner: ${dining.main_cafeteria.hours.dinner}</p>
                </div>
                <div class="info-card">
                    <h4>${dining.food_court.name}</h4>
                    <p>${dining.food_court.hours}</p>
                </div>
                <div class="info-card">
                    <h4>${dining.cafe.name}</h4>
                    <p>${dining.cafe.hours}</p>
                </div>`;
            }

            formatMealPlans() {
                const plans = campusDatabase.dining.main_cafeteria.meal_plans;
                return `💳 <strong>Meal Plan Options:</strong>
                <div class="info-card">
                    <h4>Available Plans</h4>
                    <p>${plans.map(plan => `• ${plan}`).join('<br>')}</p>
                </div>
                <div class="info-card">
                    <h4>Payment Methods</h4>
                    <p>${campusDatabase.dining.main_cafeteria.payment}</p>
                </div>
                Contact Financial Aid for meal plan assistance!`;
            }

            formatGymInfo() {
                const gym = campusDatabase.facilities.gym;
                return `💪 <strong>${gym.name}</strong><br>
                📍 Location: ${gym.location}<br>
                🕐 Hours: ${gym.hours.weekday} (weekdays), ${gym.hours.weekend} (weekends)<br><br>
                <strong>Amenities:</strong>
                <div class="info-card">
                    <h4>What's Available</h4>
                    <p>${gym.amenities.map(item => `• ${item}`).join('<br>')}</p>
                </div>
                <div class="info-card">
                    <h4>Membership</h4>
                    <p>${gym.membership}</p>
                </div>`;
            }

            formatComputerLabs() {
                const labs = campusDatabase.facilities.computer_labs;
                return `💻 <strong>Computer Labs:</strong>
                ${labs.map(lab => 
                    `<div class="info-card">
                        <h4>${lab.name}</h4>
                        <p>📍 ${lab.location}<br>
                        💺 ${lab.capacity}<br>
                        💿 ${lab.software}</p>
                    </div>`
                ).join('')}
                All labs are free for students with valid ID!`;
            }

            formatSchedules() {
                const schedule = campusDatabase.schedules;
                return `📅 <strong>Academic Calendar:</strong>
                <div class="info-card">
                    <h4>Fall Semester</h4>
                    <p>Start: ${schedule.academic.fall_semester.start}<br>
                    End: ${schedule.academic.fall_semester.end}<br>
                    Finals: ${schedule.academic.fall_semester.finals}</p>
                </div>
                <div class="info-card">
                    <h4>Spring Semester</h4>
                    <p>Start: ${schedule.academic.spring_semester.start}<br>
                    End: ${schedule.academic.spring_semester.end}<br>
                    Finals: ${schedule.academic.spring_semester.finals}</p>
                </div>
                <div class="info-card">
                    <h4>Summer Session</h4>
                    <p>Start: ${schedule.academic.summer_session.start}<br>
                    End: ${schedule.academic.summer_session.end}</p>
                </div>`;
            }

            formatRegistrationInfo() {
                const reg = campusDatabase.administrative.registration;
                return `📝 <strong>Course Registration Process:</strong>
                <div class="info-card">
                    <h4>Steps to Register</h4>
                    <p>${reg.process.join('<br>')}</p>
                </div>
                <div class="info-card">
                    <h4>Registration Deadlines</h4>
                    <p>Fall: ${reg.deadlines.fall}<br>
                    Spring: ${reg.deadlines.spring}<br>
                    Summer: ${reg.deadlines.summer}</p>
                </div>
                <div class="info-card">
                    <h4>Add/Drop Period</h4>
                    <p>${reg.add_drop}</p>
                </div>`;
            }

            formatTuitionInfo() {
                const payment = campusDatabase.administrative.tuition_payment;
                return `💰 <strong>Tuition Payment Information:</strong>
                <div class="info-card">
                    <h4>Payment Methods</h4>
                    <p>${payment.methods.map(method => `• ${method}`).join('<br>')}</p>
                </div>
                <div class="info-card">
                    <h4>Payment Deadlines</h4>
                    <p>Fall: ${payment.deadlines.fall}<br>
                    Spring: ${payment.deadlines.spring}<br>
                    Summer: ${payment.deadlines.summer}</p>
                </div>
                <div class="info-card">
                    <h4>Payment Plans</h4>
                    <p>${payment.payment_plans}</p>
                </div>`;
            }

            formatFinancialAid() {
                const aid = campusDatabase.administrative.financial_aid;
                return `🎓 <strong>Financial Aid Services:</strong>
                <div class="info-card">
                    <h4>Office Location & Hours</h4>
                    <p>📍 ${aid.office}<br>
                    🕐 ${aid.hours}</p>
                </div>
                <div class="info-card">
                    <h4>Services Available</h4>
                    <p>${aid.services.map(service => `• ${service}`).join('<br>')}</p>
                </div>
                <div class="info-card">
                    <h4>Important Deadlines</h4>
                    <p>FAFSA Priority: ${aid.deadlines.fafsa}<br>
                    Scholarships: ${aid.deadlines.scholarships}</p>
                </div>`;
            }

            formatTranscriptInfo() {
                const transcript = campusDatabase.administrative.transcripts;
                return `📄 <strong>Transcript Services:</strong>
                <div class="info-card">
                    <h4>How to Request</h4>
                    <p>${transcript.request}</p>
                </div>
                <div class="info-card">
                    <h4>Processing & Fees</h4>
                    <p>Processing Time: ${transcript.processing}<br>
                    ${transcript.fees}<br>
                    Delivery: ${transcript.delivery}</p>
                </div>`;
            }

            formatContactInfo() {
                const contacts = campusDatabase.contact_info;
                return `📞 <strong>Important Contact Information:</strong>
                ${Object.entries(contacts).map(([dept, info]) => 
                    `<div class="info-card">
                        <h4>${dept.replace('_', ' ').toUpperCase()}</h4>
                        <p>📞 ${info.phone}<br>
                        ✉️ ${info.email}${info.location ? `<br>📍 ${info.location}` : ''}</p>
                    </div>`
                ).join('')}`;
            }

            formatLocationHelp() {
                return `🗺️ <strong>Campus Navigation Help:</strong>
                <div class="info-card">
                    <h4>Key Building Locations</h4>
                    <p>•
