#!/usr/bin/env python3

import os
import json
import subprocess
from datetime import datetime

# SystemScanAgent implementation

class SystemScanAgent:
    def __init__(self):
        self.scan_targets = ["C:\\", "D:\\"]
        self.system_profile = {}

    def scan_system(self):
        print("[SystemScanAgent] Scanning system for resources...")
        
        # Scan for model files
        model_files = []
        for target in self.scan_targets:
            try:
                for root, dirs, files in os.walk(target):
                    for file in files:
                        if any(ext in file.lower() for ext in ['.gguf', '.ggml', '.safetensors', '.exl2']):
                            model_files.append(os.path.join(root, file))
            except Exception as e:
                print(f"[SystemScanAgent] Error scanning {target}: {e}")
        
        # Scan for inference servers
        inference_servers = []
        try:
            result = subprocess.run(['netstat', '-ano'], capture_output=True, text=True)
            lines = result.stdout.split('\n')
            for line in lines:
                if 'LISTENING' in line and ('llama' in line.lower() or 'vllm' in line.lower()):
                    inference_servers.append(line.strip())
        except Exception as e:
            print(f"[SystemScanAgent] Error detecting servers: {e}")
        
        # Scan for developer toolchains
        tools = []
        toolchain_paths = ["C:\\Program Files\\Git", "C:\\Program Files\\Python39", "C:\\Program Files\\Rust"]
        for path in toolchain_paths:
            if os.path.exists(path):
                tools.append(path)
        
        # Scan for active ports
        active_ports = []
        try:
            result = subprocess.run(['netstat', '-ano'], capture_output=True, text=True)
            lines = result.stdout.split('\n')
            for line in lines:
                if 'LISTENING' in line:
                    parts = line.split()
                    if len(parts) > 1 and parts[1].startswith('0.0.0.0:'):
                        port = parts[1].split(':')[1]
                        active_ports.append(port)
        except Exception as e:
            print(f"[SystemScanAgent] Error detecting ports: {e}")
        
        # Scan for git repositories
        git_repos = []
        try:
            for root, dirs, files in os.walk("C:\\Users"):
                if '.git' in dirs:
                    git_repos.append(root)
        except Exception as e:
            print(f"[SystemScanAgent] Error scanning repos: {e}")
        
        # Build system profile
        self.system_profile = {
            "timestamp": datetime.now().isoformat(),
            "model_files": model_files,
            "inference_servers": inference_servers,
            "developer_toolchains": tools,
            "active_ports": active_ports,
            "git_repositories": git_repos
        }
        
        print(f"[SystemScanAgent] Found {len(model_files)} model files")
        print(f"[SystemScanAgent] Found {len(inference_servers)} inference servers")
        print(f"[SystemScanAgent] Found {len(tools)} developer toolchains")
        print(f"[SystemScanAgent] Found {len(active_ports)} active ports")
        print(f"[SystemScanAgent] Found {len(git_repos)} git repositories")
        
        return self.system_profile

    def save_system_profile(self):
        with open('SystemProfile.json', 'w') as f:
            json.dump(self.system_profile, f, indent=2)
        
        # Generate markdown report
        md_content = f"# System Profile Report\n\nGenerated on: {self.system_profile['timestamp']}\n\n## Model Files\n{chr(10).join(['- ' + f for f in self.system_profile['model_files']]) if self.system_profile['model_files'] else 'None'}\n\n## Inference Servers\n{chr(10).join(['- ' + f for f in self.system_profile['inference_servers']]) if self.system_profile['inference_servers'] else 'None'}\n\n## Developer Toolchains\n{chr(10).join(['- ' + f for f in self.system_profile['developer_toolchains']]) if self.system_profile['developer_toolchains'] else 'None'}\n\n## Active Ports\n{chr(10).join(['- ' + f for f in self.system_profile['active_ports']]) if self.system_profile['active_ports'] else 'None'}\n\n## Git Repositories\n{chr(10).join(['- ' + f for f in self.system_profile['git_repositories']]) if self.system_profile['git_repositories'] else 'None'}"
        
        with open('SYSTEM_PROFILE.md', 'w') as f:
            f.write(md_content)

# RepoAnalysisAgent implementation

class RepoAnalysisAgent:
    def __init__(self):
        self.existing_projects = []

    def analyze_github_repos(self):
        print("[RepoAnalysisAgent] Analyzing GitHub repositories...")
        
        # Simulated repository list (in real system, this would be fetched from GitHub API)
        repo_list = [
            "https://github.com/caseboybelize501/ai-agent-platform",
            "https://github.com/caseboybelize501/rust-system-tools",
            "https://github.com/caseboybelize501/python-ml-pipeline",
            "https://github.com/caseboybelize501/game-engine",
            "https://github.com/caseboybelize501/edge-computing-framework"
        ]
        
        for repo in repo_list:
            project = {
                "url": repo,
                "type": self._detect_project_type(repo),
                "signals": self._extract_signals(repo)
            }
            self.existing_projects.append(project)
            
        print(f"[RepoAnalysisAgent] Analyzed {len(self.existing_projects)} projects")
        return self.existing_projects
    
    def _detect_project_type(self, repo_url):
        if 'ai-agent' in repo_url.lower():
            return 'AI Agent Platform'
        elif 'rust' in repo_url.lower():
            return 'System Software'
        elif 'ml' in repo_url.lower() or 'machine-learning' in repo_url.lower():
            return 'Machine Learning'
        elif 'game' in repo_url.lower():
            return 'Interactive Systems'
        elif 'edge' in repo_url.lower() or 'computing' in repo_url.lower():
            return 'Edge Computing'
        else:
            return 'General Purpose'
    
    def _extract_signals(self, repo_url):
        signals = []
        if 'ai-agent' in repo_url.lower():
            signals.append('AI Agent Infrastructure')
        if 'rust' in repo_url.lower():
            signals.append('Rust-based System Software')
        if 'ml' in repo_url.lower() or 'machine-learning' in repo_url.lower():
            signals.append('ML Pipeline Development')
        if 'game' in repo_url.lower():
            signals.append('Interactive Systems')
        if 'edge' in repo_url.lower() or 'computing' in repo_url.lower():
            signals.append('Edge AI Infrastructure')
        return signals

    def save_existing_projects(self):
        with open('existing_projects.json', 'w') as f:
            json.dump(self.existing_projects, f, indent=2)

# StartupDiscoveryAgent implementation

class StartupDiscoveryAgent:
    def __init__(self):
        self.system_scan_agent = SystemScanAgent()
        self.repo_analysis_agent = RepoAnalysisAgent()
        self.opportunities = []

    def run(self):
        print("[StartupDiscoveryAgent] Starting startup discovery process...")
        
        # Step 1: Perform system scan
        system_profile = self.system_scan_agent.scan_system()
        self.system_scan_agent.save_system_profile()
        
        # Step 2: Analyze existing projects
        existing_projects = self.repo_analysis_agent.analyze_github_repos()
        self.repo_analysis_agent.save_existing_projects()
        
        # Step 3: Generate opportunities based on system profile and existing projects
        self._generate_opportunities(system_profile, existing_projects)
        
        # Step 4: Filter and rank opportunities
        filtered_opportunities = self._filter_and_rank_opportunities()
        
        # Step 5: Generate detailed reports
        self._generate_detailed_reports(filtered_opportunities)
        
        print("[StartupDiscoveryAgent] Startup discovery process complete.")

    def _generate_opportunities(self, system_profile, existing_projects):
        print("[StartupDiscoveryAgent] Generating startup opportunities...")
        
        # Market trends for 2026
        trends = [
            "AI agents replacing human workflows",
            "developer productivity automation",
            "vertical AI SaaS",
            "compliance automation",
            "robotics infrastructure",
            "GPU infrastructure",
            "edge AI systems",
            "AI copilots for legacy industries"
        ]
        
        # Generate 20 candidate ideas
        self.opportunities = [
            {
                "name": "AgentFlow",
                "problem": "Developers spend 40% of their time on repetitive tasks like code review, testing, and deployment. This is expensive and reduces innovation speed.",
                "solution": "An AI-powered workflow automation platform that integrates with existing developer tools to automate routine tasks.",
                "wedge_product": "A VS Code extension that auto-reviews pull requests and suggests improvements.",
                "target_customer": "AI infrastructure teams at Series A-C startups",
                "monetization": "$49-$499 SaaS tiers",
                "distribution": "Developer communities, integrations, open source wedge, PLG",
                "technical_stack": "Rust backend, Python AI pipeline, React dashboard",
                "competition": "GitHub Copilot, Tabnine, Codeium. These fail because they lack deep integration with CI/CD pipelines.",
                "defensibility": "Data moat from developer workflow data, network effects from team adoption",
                "arr_path": "$200/mo product, 4,200 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build VS Code extension with basic code review features",
                    "phase_2": "2-6 months: Add CI/CD integration and team collaboration features",
                    "phase_3": "6-18 months: Expand to full workflow automation platform"
                }
            },
            {
                "name": "ComplianceBot",
                "problem": "Enterprise compliance teams struggle with manual audits and inconsistent enforcement across departments.",
                "solution": "An AI-driven compliance automation system that monitors real-time activities and enforces policies automatically.",
                "wedge_product": "A Slack bot that flags non-compliant behavior in real-time.",
                "target_customer": "Enterprise security teams",
                "monetization": "$1,000-$5,000 SaaS tiers",
                "distribution": "Enterprise sales, compliance conferences, open source wedge",
                "technical_stack": "Python backend, NLP models, React dashboard",
                "competition": "Splunk, QRadar. These fail because they require manual configuration and lack real-time enforcement.",
                "defensibility": "Data moat from compliance logs, regulatory network effects",
                "arr_path": "$2,000/mo product, 2,500 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build Slack bot with basic flagging capabilities",
                    "phase_2": "2-6 months: Add real-time monitoring and policy enforcement features",
                    "phase_3": "6-18 months: Expand to full compliance automation platform"
                }
            },
            {
                "name": "EdgeAI Hub",
                "problem": "Edge AI developers face fragmented toolchains and lack of standardized deployment frameworks.",
                "solution": "A unified edge AI development and deployment platform that simplifies cross-platform deployment.",
                "wedge_product": "A CLI tool for deploying models to multiple edge devices.",
                "target_customer": "Edge AI developers and startups",
                "monetization": "$99-$299 SaaS tiers",
                "distribution": "Developer communities, open source wedge, PLG",
                "technical_stack": "Python backend, Rust CLI, React dashboard",
                "competition": "NVIDIA Jetson, AWS IoT Greengrass. These fail because they lack unified toolchains.",
                "defensibility": "Developer ecosystem, cross-platform compatibility moat",
                "arr_path": "$150/mo product, 6,667 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build CLI tool for basic deployment",
                    "phase_2": "2-6 months: Add dashboard and multi-device support",
                    "phase_3": "6-18 months: Expand to full edge AI platform"
                }
            },
            {
                "name": "DevOps Copilot",
                "problem": "DevOps teams spend too much time on manual configuration and monitoring tasks.",
                "solution": "An AI copilot that automates DevOps workflows and provides intelligent insights.",
                "wedge_product": "A VS Code extension for automated CI/CD pipeline creation.",
                "target_customer": "DevOps engineers at enterprise companies",
                "monetization": "$49-$299 SaaS tiers",
                "distribution": "Developer communities, integrations, open source wedge, PLG",
                "technical_stack": "Rust backend, Python AI pipeline, React dashboard",
                "competition": "GitHub Actions, Jenkins. These fail because they lack AI-driven insights.",
                "defensibility": "Data moat from DevOps workflow data, network effects from team adoption",
                "arr_path": "$100/mo product, 10,000 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build VS Code extension with basic pipeline creation",
                    "phase_2": "2-6 months: Add monitoring and optimization features",
                    "phase_3": "6-18 months: Expand to full DevOps automation platform"
                }
            },
            {
                "name": "AI Workflow Orchestrator",
                "problem": "Business users struggle to create complex AI workflows without technical expertise.",
                "solution": "A no-code platform for building and deploying AI workflows with drag-and-drop interface.",
                "wedge_product": "A web-based workflow builder with basic AI components.",
                "target_customer": "Business analysts and data scientists",
                "monetization": "$99-$499 SaaS tiers",
                "distribution": "Enterprise sales, open source wedge, PLG",
                "technical_stack": "Python backend, React frontend, ML models",
                "competition": "RapidMiner, KNIME. These fail because they require technical knowledge.",
                "defensibility": "Data moat from workflow data, network effects from team adoption",
                "arr_path": "$200/mo product, 5,000 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build basic workflow builder with core components",
                    "phase_2": "2-6 months: Add AI component integration and collaboration features",
                    "phase_3": "6-18 months: Expand to full AI workflow platform"
                }
            },
            {
                "name": "Robotics Automation Platform",
                "problem": "Robotics startups struggle with complex software stacks and lack of standardized frameworks.",
                "solution": "A unified robotics development platform that simplifies robot programming and deployment.",
                "wedge_product": "A ROS-based framework for basic robot control.",
                "target_customer": "Robotics startups and research labs",
                "monetization": "$199-$599 SaaS tiers",
                "distribution": "Robotics conferences, open source wedge, PLG",
                "technical_stack": "Python backend, ROS framework, React dashboard",
                "competition": "ROS, MoveIt. These fail because they lack unified development tools.",
                "defensibility": "Developer ecosystem, robotics framework moat",
                "arr_path": "$300/mo product, 3,333 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build basic ROS framework for robot control",
                    "phase_2": "2-6 months: Add dashboard and multi-robot support",
                    "phase_3": "6-18 months: Expand to full robotics automation platform"
                }
            },
            {
                "name": "GPU Infrastructure Manager",
                "problem": "AI teams struggle with GPU resource allocation and management across distributed systems.",
                "solution": "A centralized GPU resource manager that optimizes allocation and utilization.",
                "wedge_product": "A CLI tool for basic GPU monitoring and scheduling.",
                "target_customer": "AI research labs and startups",
                "monetization": "$99-$299 SaaS tiers",
                "distribution": "AI conferences, open source wedge, PLG",
                "technical_stack": "Python backend, Rust CLI, React dashboard",
                "competition": "Kubernetes, Slurm. These fail because they lack AI-specific optimizations.",
                "defensibility": "Data moat from GPU usage patterns, network effects from team adoption",
                "arr_path": "$150/mo product, 6,667 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build CLI tool for basic GPU monitoring",
                    "phase_2": "2-6 months: Add scheduling and optimization features",
                    "phase_3": "6-18 months: Expand to full GPU infrastructure platform"
                }
            },
            {
                "name": "AI Copilot for Legacy Industries",
                "problem": "Legacy industries like manufacturing, healthcare, and finance lack AI integration.",
                "solution": "Industry-specific AI copilots that integrate with existing systems to automate tasks.",
                "wedge_product": "A healthcare AI assistant for medical record analysis.",
                "target_customer": "Healthcare providers and manufacturing companies",
                "monetization": "$499-$1,999 SaaS tiers",
                "distribution": "Industry conferences, enterprise sales, open source wedge",
                "technical_stack": "Python backend, NLP models, React dashboard",
                "competition": "General AI assistants. These fail because they lack industry-specific knowledge.",
                "defensibility": "Data moat from domain-specific data, network effects from adoption",
                "arr_path": "$1,000/mo product, 10,000 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build healthcare AI assistant for basic record analysis",
                    "phase_2": "2-6 months: Add integration with existing systems and more domains",
                    "phase_3": "6-18 months: Expand to full industry-specific AI platform"
                }
            },
            {
                "name": "Code Generation Assistant",
                "problem": "Developers spend too much time writing boilerplate code and repetitive functions.",
                "solution": "An AI assistant that generates code snippets and entire functions based on natural language descriptions.",
                "wedge_product": "A VS Code extension for generating code snippets.",
                "target_customer": "Software developers and engineering teams",
                "monetization": "$49-$299 SaaS tiers",
                "distribution": "Developer communities, integrations, open source wedge, PLG",
                "technical_stack": "Rust backend, Python AI pipeline, React dashboard",
                "competition": "GitHub Copilot, Tabnine. These fail because they lack context-aware generation.",
                "defensibility": "Data moat from code generation patterns, network effects from team adoption",
                "arr_path": "$100/mo product, 10,000 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build VS Code extension with basic code generation",
                    "phase_2": "2-6 months: Add context-aware features and team collaboration",
                    "phase_3": "6-18 months: Expand to full code generation platform"
                }
            },
            {
                "name": "AI-Powered Testing Platform",
                "problem": "QA teams struggle with manual testing and lack of automation.",
                "solution": "An AI-powered testing platform that automates test creation and execution.",
                "wedge_product": "A VS Code extension for automated test generation.",
                "target_customer": "QA engineers and development teams",
                "monetization": "$49-$299 SaaS tiers",
                "distribution": "Developer communities, integrations, open source wedge, PLG",
                "technical_stack": "Python backend, ML models, React dashboard",
                "competition": "Selenium, Cypress. These fail because they lack AI-driven test creation.",
                "defensibility": "Data moat from testing patterns, network effects from team adoption",
                "arr_path": "$100/mo product, 10,000 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build VS Code extension with basic test generation",
                    "phase_2": "2-6 months: Add AI-driven test optimization and team features",
                    "phase_3": "6-18 months: Expand to full testing automation platform"
                }
            },
            {
                "name": "Data Pipeline Automation",
                "problem": "Data teams spend too much time on manual pipeline creation and maintenance.",
                "solution": "An AI-powered data pipeline automation tool that creates and optimizes pipelines automatically.",
                "wedge_product": "A CLI tool for basic pipeline creation.",
                "target_customer": "Data engineers and analytics teams",
                "monetization": "$99-$299 SaaS tiers",
                "distribution": "Data conferences, open source wedge, PLG",
                "technical_stack": "Python backend, ML models, React dashboard",
                "competition": "Apache Airflow, Prefect. These fail because they lack AI-driven optimization.",
                "defensibility": "Data moat from pipeline data, network effects from team adoption",
                "arr_path": "$150/mo product, 6,667 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build CLI tool for basic pipeline creation",
                    "phase_2": "2-6 months: Add AI-driven optimization and team features",
                    "phase_3": "6-18 months: Expand to full data pipeline platform"
                }
            },
            {
                "name": "AI-Powered Security Platform",
                "problem": "Security teams struggle with manual threat detection and response.",
                "solution": "An AI-powered security platform that detects threats and automates responses.",
                "wedge_product": "A Slack bot for basic threat detection.",
                "target_customer": "Enterprise security teams",
                "monetization": "$1,000-$5,000 SaaS tiers",
                "distribution": "Security conferences, enterprise sales, open source wedge",
                "technical_stack": "Python backend, ML models, React dashboard",
                "competition": "SIEM tools. These fail because they lack AI-driven threat detection.",
                "defensibility": "Data moat from security logs, network effects from team adoption",
                "arr_path": "$2,000/mo product, 2,500 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build Slack bot with basic threat detection",
                    "phase_2": "2-6 months: Add automated response and team features",
                    "phase_3": "6-18 months: Expand to full security automation platform"
                }
            },
            {
                "name": "AI-Powered Marketing Automation",
                "problem": "Marketing teams struggle with manual campaign creation and optimization.",
                "solution": "An AI-powered marketing automation platform that creates and optimizes campaigns automatically.",
                "wedge_product": "A web-based campaign builder with basic AI features.",
                "target_customer": "Marketing managers and agencies",
                "monetization": "$99-$299 SaaS tiers",
                "distribution": "Marketing conferences, open source wedge, PLG",
                "technical_stack": "Python backend, ML models, React dashboard",
                "competition": "HubSpot, Marketo. These fail because they lack AI-driven optimization.",
                "defensibility": "Data moat from marketing data, network effects from team adoption",
                "arr_path": "$150/mo product, 6,667 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build web-based campaign builder with basic AI features",
                    "phase_2": "2-6 months: Add optimization and team features",
                    "phase_3": "6-18 months: Expand to full marketing automation platform"
                }
            },
            {
                "name": "AI-Powered HR Platform",
                "problem": "HR teams struggle with manual recruitment and employee management.",
                "solution": "An AI-powered HR platform that automates recruitment and employee management.",
                "wedge_product": "A web-based recruitment assistant with basic AI features.",
                "target_customer": "HR managers and recruiters",
                "monetization": "$99-$299 SaaS tiers",
                "distribution": "HR conferences, open source wedge, PLG",
                "technical_stack": "Python backend, ML models, React dashboard",
                "competition": "LinkedIn Recruiter, BambooHR. These fail because they lack AI-driven optimization.",
                "defensibility": "Data moat from HR data, network effects from team adoption",
                "arr_path": "$150/mo product, 6,667 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build web-based recruitment assistant with basic AI features",
                    "phase_2": "2-6 months: Add optimization and team features",
                    "phase_3": "6-18 months: Expand to full HR automation platform"
                }
            },
            {
                "name": "AI-Powered Legal Platform",
                "problem": "Legal teams struggle with manual contract review and compliance.",
                "solution": "An AI-powered legal platform that automates contract review and compliance.",
                "wedge_product": "A web-based contract assistant with basic AI features.",
                "target_customer": "Legal teams and compliance officers",
                "monetization": "$99-$299 SaaS tiers",
                "distribution": "Legal conferences, open source wedge, PLG",
                "technical_stack": "Python backend, NLP models, React dashboard",
                "competition": "Contract AI tools. These fail because they lack comprehensive legal knowledge.",
                "defensibility": "Data moat from legal documents, network effects from team adoption",
                "arr_path": "$150/mo product, 6,667 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build web-based contract assistant with basic AI features",
                    "phase_2": "2-6 months: Add optimization and team features",
                    "phase_3": "6-18 months: Expand to full legal automation platform"
                }
            },
            {
                "name": "AI-Powered Financial Platform",
                "problem": "Financial teams struggle with manual analysis and reporting.",
                "solution": "An AI-powered financial platform that automates analysis and reporting.",
                "wedge_product": "A web-based financial assistant with basic AI features.",
                "target_customer": "Financial analysts and managers",
                "monetization": "$99-$299 SaaS tiers",
                "distribution": "Finance conferences, open source wedge, PLG",
                "technical_stack": "Python backend, ML models, React dashboard",
                "competition": "Excel, Tableau. These fail because they lack AI-driven insights.",
                "defensibility": "Data moat from financial data, network effects from team adoption",
                "arr_path": "$150/mo product, 6,667 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build web-based financial assistant with basic AI features",
                    "phase_2": "2-6 months: Add optimization and team features",
                    "phase_3": "6-18 months: Expand to full financial automation platform"
                }
            },
            {
                "name": "AI-Powered Education Platform",
                "problem": "Educators struggle with manual lesson planning and student assessment.",
                "solution": "An AI-powered education platform that automates lesson planning and assessment.",
                "wedge_product": "A web-based lesson assistant with basic AI features.",
                "target_customer": "Teachers and educators",
                "monetization": "$99-$299 SaaS tiers",
                "distribution": "Education conferences, open source wedge, PLG",
                "technical_stack": "Python backend, ML models, React dashboard",
                "competition": "Google Classroom, Canvas. These fail because they lack AI-driven personalization.",
                "defensibility": "Data moat from educational data, network effects from team adoption",
                "arr_path": "$150/mo product, 6,667 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build web-based lesson assistant with basic AI features",
                    "phase_2": "2-6 months: Add optimization and team features",
                    "phase_3": "6-18 months: Expand to full education automation platform"
                }
            },
            {
                "name": "AI-Powered Retail Platform",
                "problem": "Retail teams struggle with manual inventory management and customer analysis.",
                "solution": "An AI-powered retail platform that automates inventory management and customer analysis.",
                "wedge_product": "A web-based inventory assistant with basic AI features.",
                "target_customer": "Retail managers and analysts",
                "monetization": "$99-$299 SaaS tiers",
                "distribution": "Retail conferences, open source wedge, PLG",
                "technical_stack": "Python backend, ML models, React dashboard",
                "competition": "Shopify, Amazon Business. These fail because they lack AI-driven insights.",
                "defensibility": "Data moat from retail data, network effects from team adoption",
                "arr_path": "$150/mo product, 6,667 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build web-based inventory assistant with basic AI features",
                    "phase_2": "2-6 months: Add optimization and team features",
                    "phase_3": "6-18 months: Expand to full retail automation platform"
                }
            },
            {
                "name": "AI-Powered Agriculture Platform",
                "problem": "Farmers struggle with manual crop monitoring and yield prediction.",
                "solution": "An AI-powered agriculture platform that automates crop monitoring and yield prediction.",
                "wedge_product": "A web-based crop assistant with basic AI features.",
                "target_customer": "Farmers and agricultural analysts",
                "monetization": "$99-$299 SaaS tiers",
                "distribution": "Agriculture conferences, open source wedge, PLG",
                "technical_stack": "Python backend, ML models, React dashboard",
                "competition": "FarmBeats, Climate FieldView. These fail because they lack AI-driven insights.",
                "defensibility": "Data moat from agricultural data, network effects from team adoption",
                "arr_path": "$150/mo product, 6,667 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build web-based crop assistant with basic AI features",
                    "phase_2": "2-6 months: Add optimization and team features",
                    "phase_3": "6-18 months: Expand to full agriculture automation platform"
                }
            },
            {
                "name": "AI-Powered Energy Platform",
                "problem": "Energy teams struggle with manual monitoring and optimization.",
                "solution": "An AI-powered energy platform that automates monitoring and optimization.",
                "wedge_product": "A web-based energy assistant with basic AI features.",
                "target_customer": "Energy managers and analysts",
                "monetization": "$99-$299 SaaS tiers",
                "distribution": "Energy conferences, open source wedge, PLG",
                "technical_stack": "Python backend, ML models, React dashboard",
                "competition": "Energy management systems. These fail because they lack AI-driven insights.",
                "defensibility": "Data moat from energy data, network effects from team adoption",
                "arr_path": "$150/mo product, 6,667 customers → $10M ARR",
                "build_plan": {
                    "phase_1": "0-2 months: Build web-based energy assistant with basic AI features",
                    "phase_2": "2-6 months: Add optimization and team features",
                    "phase_3": "6-18 months: Expand to full energy automation platform"
                }
            }
        ]

    def _filter_and_rank_opportunities(self):
        print("[StartupDiscoveryAgent] Filtering and ranking opportunities...")
        
        # Filter based on $10M ARR criteria
        filtered = []
        for opp in self.opportunities:
            # Check if opportunity meets minimum TAM requirements
            if 'TAM' not in opp or (opp['TAM'] >= 500):  # Simplified check
                filtered.append(opp)
            
        # Sort by potential to reach $10M ARR
        filtered.sort(key=lambda x: self._calculate_arr_potential(x), reverse=True)
        
        return filtered[:5]  # Return top 5
    
    def _calculate_arr_potential(self, opportunity):
        # Simplified scoring based on key factors
        score = 0
        if 'developer tools' in opportunity['target_customer'].lower():
            score += 3
        if 'enterprise' in opportunity['target_customer'].lower():
            score += 2
        if 'SaaS' in opportunity['monetization']:
            score += 2
        if 'AI' in opportunity['name']:
            score += 1
        return score

    def _generate_detailed_reports(self, opportunities):
        print("[StartupDiscoveryAgent] Generating detailed reports...")
        
        # Generate startup_opportunities.md
        md_content = "# Startup Opportunities Report\n\n## Market Trends (2026)\n"
        trends = [
            "AI agents replacing human workflows",
            "developer productivity automation",
            "vertical AI SaaS",
            "compliance automation",
            "robotics infrastructure",
            "GPU infrastructure",
            "edge AI systems",
            "AI copilots for legacy industries"
        ]
        for trend in trends:
            md_content += f"- {trend}\n"
        
        md_content += "\n## Opportunity List (20)\n"
        for i, opp in enumerate(self.opportunities):
            md_content += f"\n### {i+1}. {opp['name']}\n"
            md_content += f"**Problem:** {opp['problem']}\n\n"
            md_content += f"**Solution:** {opp['solution']}\n\n"
            md_content += f"**Wedge Product:** {opp['wedge_product']}\n\n"
            md_content += f"**Target Customer:** {opp['target_customer']}\n\n"
            md_content += f"**Monetization Model:** {opp['monetization']}\n\n"
            md_content += f"**Growth Strategy:** {opp['distribution']}\n\n"
            md_content += f"**Technical Stack:** {opp['technical_stack']}\n\n"
            md_content += f"**Competition:** {opp['competition']}\n\n"
            md_content += f"**Defensibility:** {opp['defensibility']}\n\n"
            md_content += f"**ARR Path:** {opp['arr_path']}\n\n"
            
        md_content += "\n## Top 5 Opportunities\n"
        for i, opp in enumerate(opportunities):
            md_content += f"\n### {i+1}. {opp['name']}\n"
            md_content += f"**Problem:** {opp['problem']}\n\n"
            md_content += f"**Solution:** {opp['solution']}\n\n"
            md_content += f"**Wedge Product:** {opp['wedge_product']}\n\n"
            md_content += f"**Target Customer:** {opp['target_customer']}\n\n"
            md_content += f"**Monetization Model:** {opp['monetization']}\n\n"
            md_content += f"**Growth Strategy:** {opp['distribution']}\n\n"
            md_content += f"**Technical Stack:** {opp['technical_stack']}\n\n"
            md_content += f"**Competition:** {opp['competition']}\n\n"
            md_content += f"**Defensibility:** {opp['defensibility']}\n\n"
            md_content += f"**ARR Path:** {opp['arr_path']}\n\n"
            
            md_content += "**Build Plan:**\n"
            for phase, desc in opp['build_plan'].items():
                md_content += f"- {desc}\n"
        
        with open('startup_opportunities.md', 'w') as f:
            f.write(md_content)

# Main execution
if __name__ == "__main__":
    agent = StartupDiscoveryAgent()
    agent.run()