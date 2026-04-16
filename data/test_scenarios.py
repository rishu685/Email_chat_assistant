"""
10 Test Scenarios for Email Generation Assistant Evaluation
Each scenario includes: Intent, Facts, Tone, and Human Reference Email
"""

TEST_SCENARIOS = [
    {
        "id": 1,
        "intent": "Follow up after an initial client consultation meeting",
        "facts": [
            "Consultation was held on Tuesday afternoon",
            "Client expressed interest in Q3 implementation",
            "Budget of $45,000 was tentatively approved",
            "Next meeting scheduled for one week from today"
        ],
        "tone": "professional and warm",
        "reference_email": """Dear Sarah,

Thank you for taking the time to meet with us on Tuesday. I truly appreciated the opportunity to learn more about your organization's goals and vision for the upcoming quarter.

As we discussed, we believe our solution aligns perfectly with your Q3 implementation timeline. I'm pleased that we were able to align on the tentative budget of $45,000, which provides a solid foundation for the project scope we outlined.

I'm looking forward to our next meeting scheduled for next week, where we'll dive deeper into the implementation details and address any remaining questions.

In the meantime, please don't hesitate to reach out if anything comes up or if you need any additional information.

Best regards,
[Your Name]"""
    },
    {
        "id": 2,
        "intent": "Request urgent action on a stalled project",
        "facts": [
            "Project deadline was last Friday",
            "Deliverables are 3 weeks overdue",
            "Client is experiencing business impact from the delay",
            "Need immediate status update and recovery plan"
        ],
        "tone": "urgent and direct",
        "reference_email": """Hi Mike,

I need your immediate attention on the status of our project. As you know, the deadline was last Friday, and we're now three weeks past our committed delivery date.

This delay is directly impacting our client's business operations, and we need to address this immediately. I'm requesting:

1. A detailed status update by EOD today
2. A comprehensive recovery plan with realistic milestones
3. Daily updates until we're back on schedule

This is a critical situation that requires our immediate focus. Please prioritize this above other tasks.

Let's schedule a call for tomorrow morning at 9 AM to discuss next steps.

Thanks,
[Your Name]"""
    },
    {
        "id": 3,
        "intent": "Congratulate colleague on promotion and offer support",
        "facts": [
            "Sarah was promoted to Senior Manager",
            "Promotion was announced this morning",
            "New role includes management of the analytics team",
            "Sarah's hard work and dedication made her the perfect fit"
        ],
        "tone": "genuine and encouraging",
        "reference_email": """Hi Sarah,

Congratulations on your well-deserved promotion to Senior Manager! When I heard the news this morning, I wasn't surprised one bit—this recognition is a perfect reflection of your hard work, dedication, and leadership.

Leading the analytics team is a tremendous opportunity, and I have no doubt you'll do an outstanding job. Your strategic thinking and collaborative approach will be invaluable in this role.

I'd love to catch up soon and hear about your vision for the team. In the meantime, please know that I'm here to support you in any way I can as you transition into this new position.

Again, congratulations! You've truly earned this.

Best,
[Your Name]"""
    },
    {
        "id": 4,
        "intent": "Request proposal and pricing information for services",
        "facts": [
            "Looking for managed IT services for 150 employees",
            "Need pricing for cloud infrastructure and support",
            "Implementation must start by month-end",
            "Technology stack includes AWS and hybrid cloud setup"
        ],
        "tone": "formal and business-like",
        "reference_email": """Dear Jordan,

I am writing to request a comprehensive proposal for managed IT services for our organization. We currently have 150 employees and are looking to migrate aspects of our operations to a hybrid cloud environment utilizing AWS and our existing infrastructure.

Specifically, we need pricing and service level information for:

1. Managed IT services and support for 150 users
2. Cloud infrastructure management and optimization
3. Security and compliance monitoring

Given our timeline, we would need implementation to commence by the end of this month. Could you please provide a detailed proposal with pricing by end of week?

Additionally, if you have case studies or references from similar implementations, we would appreciate reviewing those materials.

Thank you for your attention to this matter. I look forward to hearing from you.

Sincerely,
[Your Name]"""
    },
    {
        "id": 5,
        "intent": "Apologize for missed deadline and provide remediation plan",
        "facts": [
            "Deliverables were due March 15th but submitted March 22nd",
            "Delay caused by resource constraints and technical issues",
            "Implementing enhanced quality assurance process going forward",
            "Offering 10% service credit as gesture of goodwill"
        ],
        "tone": "apologetic but solution-focused",
        "reference_email": """Dear Alex,

I want to sincerely apologize for missing our March 15th deadline. We delivered your materials on March 22nd, and I understand how frustrating this delay has been for your team.

The delay was caused by resource constraints and some technical challenges we encountered, but that doesn't excuse us from our commitment. We take our promises seriously, and we fell short this time.

Here's what we're doing to ensure this doesn't happen again:

1. Implementing an enhanced quality assurance process with earlier checkpoints
2. Adding buffer time to our project schedules
3. Assigning a dedicated point person for your account

Additionally, as a gesture of goodwill, we'd like to apply a 10% service credit to your next invoice. Please let me know if this is acceptable and if there's anything else we can do to make this right.

Again, I apologize for the inconvenience. We value your partnership and appreciate your patience as we implement these improvements.

Best regards,
[Your Name]"""
    },
    {
        "id": 6,
        "intent": "Introduce new team member to stakeholder group",
        "facts": [
            "New account manager is Jennifer Chen",
            "Jennifer has 8 years of enterprise software experience",
            "She will be the primary contact for Q2 and Q3 projects",
            "Team is excited to work with Jennifer"
        ],
        "tone": "informative and welcoming",
        "reference_email": """Hi Everyone,

I'm writing to introduce Jennifer Chen, who will be joining our team as an Account Manager effective immediately. Jennifer brings eight years of enterprise software implementation experience and will be an excellent addition to our organization.

Going forward, Jennifer will be your primary contact for all Q2 and Q3 projects. She has comprehensive knowledge of our offerings and is deeply committed to ensuring your success. You can reach her at jennifer.chen@company.com or (555) 123-4567.

Our entire team is thrilled to work with Jennifer, and we're confident she'll provide outstanding support for all your initiatives. Please feel free to connect with her directly to discuss your current projects and upcoming needs.

Welcome to the team, Jennifer! We look forward to working with all of you.

Best regards,
[Your Name]"""
    },
    {
        "id": 7,
        "intent": "Request budget approval for critical software tools",
        "facts": [
            "Need approval for $75,000 annual software licensing",
            "Tools will streamline workflow and save 100+ hours annually",
            "Solution expected to increase team productivity by 30%",
            "ROI payback period is approximately 8 months"
        ],
        "tone": "persuasive and data-driven",
        "reference_email": """Hi Finance Team,

I'm writing to request budget approval for $75,000 for critical software tools that will significantly improve our operational efficiency.

Here are the key business metrics:

• Direct productivity gain: 100+ hours saved annually
• Team productivity increase: 30% improvement
• ROI payback period: 8 months
• Annual value realization: $120,000+

These tools will streamline our current workflow inefficiencies and provide measurable returns within the first year. Without this investment, we'll continue to operate at reduced efficiency and miss productivity opportunities.

I've attached detailed cost-benefit analysis and vendor comparisons for your review. I would appreciate approval by the end of this month so we can activate licenses before Q3.

Please let me know if you'd like to discuss the analysis in more detail.

Thanks,
[Your Name]"""
    },
    {
        "id": 8,
        "intent": "Follow up on job interview and express continued interest",
        "facts": [
            "Interview was 5 days ago",
            "Interviewer was Marcus Thompson from engineering",
            "Role is Senior Software Engineer in Cloud Infrastructure",
            "Very interested in the opportunity and company mission"
        ],
        "tone": "professional and enthusiastic",
        "reference_email": """Dear Marcus,

Thank you for the opportunity to interview for the Senior Software Engineer position in Cloud Infrastructure last week. Our discussion was stimulating, and I gained even greater appreciation for your organization's innovative approach to scalable systems.

Your team's work on the microservices architecture particularly resonated with me, and I'm genuinely excited about the possibility of contributing to such impactful projects. The company's mission aligns perfectly with my professional values and career goals.

I wanted to reiterate my strong interest in this opportunity. I believe my background in cloud architecture and distributed systems would add significant value to your team. Should you need any additional information from me, please don't hesitate to ask.

I look forward to hearing from you regarding the next steps in the interview process.

Best regards,
[Your Name]"""
    },
    {
        "id": 9,
        "intent": "Decline partnership offer professionally",
        "facts": [
            "Partnership proposal received last month",
            "Strategic misalignment with core business focus",
            "Different target markets and customer bases",
            "Appreciate the opportunity and offer relationship"
        ],
        "tone": "respectful and diplomatic",
        "reference_email": """Dear Katherine,

Thank you very much for presenting the partnership opportunity last month. We genuinely appreciated the time and thought you invested in exploring a potential collaboration between our organizations.

After careful consideration and internal discussion, we've determined that this partnership, while strategic in nature, doesn't align with our core business focus at this time. We serve different target markets and customer bases, which would create operational complexity that might dilute both organizations' efforts.

However, we have deep respect for your organization and the work you're doing in the industry. We'd certainly like to maintain our professional relationship and would welcome future discussions should market conditions or our strategic priorities change.

Thank you again for reaching out and for understanding our decision.

Best regards,
[Your Name]"""
    },
    {
        "id": 10,
        "intent": "Request detailed project status and risk assessment",
        "facts": [
            "Project is in week 4 of 12-week timeline",
            "Need comprehensive status report covering deliverables and milestones",
            "Concerned about team availability and resource allocation",
            "Meeting with executive stakeholders next Thursday"
        ],
        "tone": "concerned and analytical",
        "reference_email": """Hi Jordan,

As we're now in week 4 of our 12-week project timeline, I need to request a comprehensive status report before our executive stakeholder meeting next Thursday.

Please provide the following by end of tomorrow:

1. Detailed status on all key deliverables and milestones
2. Risk assessment including potential bottlenecks or concerns
3. Resource allocation status and any availability constraints
4. Variance analysis against the project plan
5. Any issues requiring executive attention or decision-making

I'm also concerned about maintaining our team availability throughout the remaining project duration. Can you provide specifics on resource allocation and any anticipated conflicts?

This information will be critical for the stakeholder discussion, so completeness and accuracy are essential. If you have concerns or anticipate challenges, please flag them now so we can address them proactively.

Let's schedule a brief call tomorrow morning to align on the key points.

Thanks,
[Your Name]"""
    }
]

def get_test_scenarios():
    """Return all test scenarios"""
    return TEST_SCENARIOS

def get_scenario_by_id(scenario_id: int):
    """Get a specific scenario by ID"""
    for scenario in TEST_SCENARIOS:
        if scenario["id"] == scenario_id:
            return scenario
    return None

if __name__ == "__main__":
    print(f"Total test scenarios: {len(TEST_SCENARIOS)}")
    for scenario in TEST_SCENARIOS:
        print(f"\nScenario {scenario['id']}: {scenario['intent']}")
        print(f"Tone: {scenario['tone']}")
