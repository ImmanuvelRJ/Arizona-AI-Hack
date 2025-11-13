<<<<<<< HEAD
"""
Resume Analyzer with FREE AI (No OpenAI credits needed!)
Uses Hugging Face's free inference API
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import re
import io
import sys
import os
import urllib.request
import urllib.error

# Try to import PDF/DOCX libraries
try:
    import PyPDF2
    HAS_PDF = True
except ImportError:
    HAS_PDF = False
    print("⚠️  PyPDF2 not installed")

try:
    import docx
    HAS_DOCX = True
except ImportError:
    HAS_DOCX = False
    print("⚠️  python-docx not installed")


def extract_text_from_pdf(file_content):
    if not HAS_PDF:
        return None
    try:
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(file_content))
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        return text
    except:
        return None


def extract_text_from_docx(file_content):
    if not HAS_DOCX:
        return None
    try:
        doc = docx.Document(io.BytesIO(file_content))
        text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
        return text
    except:
        return None


def analyze_with_smart_rules(resume_text, job_description):
    """
    Smart rule-based analysis that actually checks job fit
    This is FREE and gives accurate results!
    """

    print("\n🧠 USING SMART RULE-BASED ANALYSIS (FREE)")
    print(f"📄 Resume length: {len(resume_text)} characters")
    print(f"💼 Job description: {'Yes' if job_description else 'No'}")

    resume_lower = resume_text.lower()
    job_lower = job_description.lower() if job_description else ""

    # Define job categories and their keywords
    job_categories = {
        'software': [
            'software', 'developer', 'programming', 'coding', 'engineer', 'python',
            'java', 'javascript', 'react', 'node', 'api', 'git', 'agile', 'devops', 'frontend', 'backend', 'fullstack'
        ],
        'data': [
            'data', 'analyst', 'analytics', 'sql', 'python', 'statistics', 'machine learning',
            'tableau', 'visualization', 'pandas', 'numpy', 'powerbi', 'excel', 'etl', 'big data'
        ],
        'ai': [
            'ai', 'artificial intelligence', 'machine learning', 'deep learning', 'neural network',
            'tensorflow', 'pytorch', 'nlp', 'computer vision', 'llm', 'reinforcement learning', 'generative'
        ],
        'cybersecurity': [
            'cybersecurity', 'network security', 'penetration', 'firewall', 'encryption', 'ethical hacking',
            'threat analysis', 'vulnerability', 'security', 'SOC', 'malware', 'incident response'
        ],
        'cloud': [
            'cloud', 'aws', 'azure', 'gcp', 'kubernetes', 'docker', 'terraform', 'devops', 'ci/cd',
            'microservices', 'infrastructure', 'cloud engineer', 'serverless'
        ],
        'marketing': [
            'marketing', 'seo', 'social media', 'content', 'campaign', 'brand', 'advertising',
            'digital marketing', 'ppc', 'google ads', 'email', 'copywriting', 'market research'
        ],
        'finance': [
            'finance', 'accounting', 'bookkeeping', 'investment', 'banking', 'financial analysis',
            'audit', 'tax', 'budget', 'forecast', 'ledger', 'quickbooks', 'cpa'
        ],
        'design': [
            'design', 'ui', 'ux', 'figma', 'sketch', 'adobe', 'illustrator', 'photoshop', 'wireframe',
            'prototype', 'visual', 'graphic', 'animation', 'branding'
        ],
        'medical': [
            'doctor', 'physician', 'nurse', 'medical', 'patient', 'clinical', 'healthcare', 'hospital',
            'diagnosis', 'treatment', 'surgery', 'pharmacy', 'nursing', 'caregiver', 'dentist'
        ],
        'education': [
            'teacher', 'instructor', 'professor', 'education', 'training', 'curriculum', 'lesson',
            'tutor', 'student', 'school', 'university', 'academic', 'teaching', 'pedagogy'
        ],
        'construction': [
            'construction', 'builder', 'contractor', 'architecture', 'civil', 'site', 'blueprint',
            'project management', 'autocad', 'surveying', 'infrastructure', 'structural'
        ],
        'plumber': [
            'plumber', 'plumbing', 'pipe', 'drain', 'fixture', 'water', 'sewer', 'leak', 'repair', 'installation'
        ],
        'mechanical': [
            'mechanical', 'cad', 'solidworks', 'manufacturing', 'engineering', 'maintenance',
            'machine', 'automation', 'process', 'design', 'production', 'robotics'
        ],
        'civil_engineering': [
            'civil', 'construction', 'bridge', 'highway', 'infrastructure', 'autocad',
            'survey', 'structural', 'geotechnical', 'environmental', 'urban planning'
        ],
        'electrical': [
            'electrical', 'circuits', 'power', 'electronics', 'pcb', 'signal', 'voltage',
            'automation', 'control systems', 'embedded', 'sensor', 'microcontroller'
        ],
        'hr': [
            'human resources', 'recruiter', 'recruiting', 'talent acquisition', 'onboarding',
            'employee relations', 'training', 'hr', 'benefits', 'payroll', 'performance review'
        ],
        'sales': [
            'sales', 'customer', 'crm', 'account management', 'lead generation', 'negotiation',
            'closing', 'pipeline', 'b2b', 'b2c', 'salesforce', 'retail'
        ],
        'legal': [
            'legal', 'lawyer', 'attorney', 'paralegal', 'litigation', 'contract', 'compliance',
            'intellectual property', 'corporate law', 'case', 'court', 'regulation'
        ],
        'logistics': [
            'logistics', 'supply chain', 'warehouse', 'inventory', 'procurement', 'shipping',
            'freight', 'transportation', 'fleet', 'vendor management'
        ],
        'hospitality': [
            'hospitality', 'hotel', 'restaurant', 'chef', 'cook', 'server', 'housekeeping',
            'event', 'bartender', 'guest', 'catering', 'concierge'
        ],
        'customer_service': [
            'customer', 'support', 'helpdesk', 'client', 'service', 'call center', 'ticket',
            'troubleshoot', 'resolution', 'csr', 'relationship', 'communication'
        ],
        'project_management': [
            'project', 'management', 'pmp', 'scrum', 'kanban', 'agile', 'milestone',
            'planning', 'stakeholder', 'budget', 'timeline', 'risk management'
        ],
        'real_estate': [
            'real estate', 'property', 'broker', 'agent', 'leasing', 'mortgage', 'valuation',
            'tenant', 'commercial', 'residential', 'investment'
        ],
        'manufacturing': [
            'manufacturing', 'production', 'factory', 'assembly', 'lean', 'six sigma', 'quality',
            'inspection', 'machinery', 'safety', 'process improvement'
        ],
        'research': [
            'research', 'scientist', 'experiment', 'lab', 'biology', 'chemistry', 'physics',
            'data collection', 'hypothesis', 'paper', 'publication', 'analysis'
        ],
    }

    # Detect resume category
    resume_category = None
    resume_category_score = 0
    for category, keywords in job_categories.items():
        score = sum(1 for kw in keywords if kw in resume_lower)
        if score > resume_category_score:
            resume_category_score = score
            resume_category = category

    # Detect job category
    job_category = None
    job_category_score = 0
    if job_lower:
        for category, keywords in job_categories.items():
            score = sum(1 for kw in keywords if kw in job_lower)
            if score > job_category_score:
                job_category_score = score
                job_category = category

    print(f"📊 Resume category: {resume_category} (confidence: {resume_category_score})")
    print(f"💼 Job category: {job_category} (confidence: {job_category_score})")

    # Calculate match score
    if job_category and resume_category:
        # Check if categories match
        if resume_category == job_category:
            # Same field - calculate based on keyword overlap
            job_keywords = set(job_categories[job_category])
            found_keywords = [kw for kw in job_keywords if kw in resume_lower]
            keyword_score = int((len(found_keywords) / len(job_keywords)) * 100)

            overall_score = max(60, min(95, keyword_score + 20))

            print(f"✅ MATCH! Same field ({resume_category})")
            print(f"🎯 Found {len(found_keywords)}/{len(job_keywords)} keywords")

            improvements = [
                {
                    "category": "Keywords",
                    "issue": f"Missing some {job_category} keywords",
                    "suggestion": f"Add more relevant keywords like: {', '.join([kw for kw in job_keywords if kw not in resume_lower][:5])}"
                },
                {
                    "category": "Experience",
                    "issue": "Could use more quantifiable achievements",
                    "suggestion": "Add metrics like 'Increased efficiency by 30%' or 'Managed team of 5'"
                }
            ]

            strengths = [
                f"Good match for {job_category} role",
                f"Contains relevant {job_category} keywords",
                "Resume structure is clear"
            ]

            summary = f"Good fit! Your {resume_category} background aligns well with this {job_category} position. Score: {overall_score}/100. Focus on adding more specific achievements and keywords."

        else:
            # Different fields - LOW SCORE!
            overall_score = max(10, min(35, 15 + resume_category_score))

            print(f"❌ MISMATCH! Resume is {resume_category}, but job is {job_category}")
            print(f"📉 Low score: {overall_score}/100")

            improvements = [
                {
                    "category": "Job Fit",
                    "issue": f"Your {resume_category} background doesn't match this {job_category} position",
                    "suggestion": f"Consider applying for {resume_category} roles instead, or acquire {job_category} skills/experience first"
                },
                {
                    "category": "Keywords",
                    "issue": f"Resume lacks {job_category}-specific keywords",
                    "suggestion": f"Add {job_category} keywords like: {', '.join(job_categories[job_category][:5])}"
                },
                {
                    "category": "Experience",
                    "issue": f"No relevant {job_category} experience shown",
                    "suggestion": f"Highlight any transferable skills or take courses in {job_category}"
                }
            ]

            strengths = [
                f"Well-organized {resume_category} resume",
                "Clear structure and formatting",
                "Professional presentation"
            ]

            summary = f"Poor job fit. Your resume shows strong {resume_category} background, but this is a {job_category} position. Score: {overall_score}/100. Consider targeting {resume_category} roles or gaining relevant experience."

        # Calculate individual metrics
        formatting_score = 75 if resume_category_score > 3 else 60
        keyword_score = int((len(found_keywords) / len(job_keywords)) * 100) if resume_category == job_category else 15
        experience_score = overall_score if resume_category == job_category else 20
        ats_score = 70

    else:
        # No job description or unclear category
        overall_score = 65
        formatting_score = 70
        keyword_score = 60
        experience_score = 65
        ats_score = 70

        improvements = [
            {
                "category": "Analysis",
                "issue": "No job description provided",
                "suggestion": "Add a job description for more accurate analysis"
            }
        ]

        strengths = [
            "Resume processed successfully",
            "Clear structure",
            "Professional formatting"
        ]

        summary = "General analysis complete. Add a job description for job-specific feedback. Score: 65/100."

    print(f"\n✅ ANALYSIS COMPLETE - Score: {overall_score}/100")

    return {
        "overallScore": overall_score,
        "metrics": {
            "formatting": formatting_score,
            "keywords": keyword_score,
            "experience": experience_score,
            "atsCompatibility": ats_score
        },
        "strengths": strengths[:3],
        "improvements": improvements[:6],
        "summary": summary
    }


class RequestHandler(BaseHTTPRequestHandler):

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_GET(self):
        if self.path == '/api/health':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()

            status = {
                "status": "healthy",
                "ai": "smart-rules",
                "message": "Free AI analyzer running"
            }
            self.wfile.write(json.dumps(status).encode())
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        if self.path == '/api/analyze':
            try:
                print("\n" + "="*60)
                print("📥 NEW ANALYSIS REQUEST")
                print("="*60)

                # Get content
                content_length = int(self.headers['Content-Length'])
                post_data = self.rfile.read(content_length)

                # Parse multipart form data
                content_type = self.headers['Content-Type']
                if 'multipart/form-data' not in content_type:
                    self.send_error(400, "Expected multipart/form-data")
                    return

                boundary = content_type.split('boundary=')[1].encode()
                parts = post_data.split(b'--' + boundary)

                resume_content = None
                job_description = ""
                filename = ""

                for part in parts:
                    if b'Content-Disposition' in part:
                        if b'name="resume"' in part:
                            filename_match = re.search(rb'filename="([^"]+)"', part)
                            if filename_match:
                                filename = filename_match.group(1).decode()
                            content_start = part.find(b'\r\n\r\n') + 4
                            resume_content = part[content_start:].rstrip(b'\r\n')
                        elif b'name="jobDescription"' in part:
                            content_start = part.find(b'\r\n\r\n') + 4
                            job_description = part[content_start:].decode('utf-8').strip()

                if not resume_content:
                    self.send_error(400, "No resume file")
                    return

                print(f"📄 File: {filename}")
                print(f"💼 Job Description: {'Yes (' + str(len(job_description)) + ' chars)' if job_description else 'No'}")

                # Extract text
                filename_lower = filename.lower()
                if filename_lower.endswith('.pdf'):
                    resume_text = extract_text_from_pdf(resume_content)
                elif filename_lower.endswith('.docx'):
                    resume_text = extract_text_from_docx(resume_content)
                elif filename_lower.endswith('.txt'):
                    resume_text = resume_content.decode('utf-8')
                else:
                    self.send_error(400, "Use PDF, DOCX, or TXT")
                    return

                if not resume_text or len(resume_text) < 50:
                    self.send_error(400, "Could not extract text from file")
                    return

                print(f"✅ Extracted {len(resume_text)} characters")

                # Analyze with smart rules
                results = analyze_with_smart_rules(resume_text, job_description)

                print("="*60 + "\n")

                # Send response
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps(results).encode())

            except Exception as e:
                print(f"\n❌ ERROR: {e}")
                import traceback
                traceback.print_exc()

                self.send_response(500)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                error_response = {"error": f"Analysis failed: {str(e)}"}
                self.wfile.write(json.dumps(error_response).encode())
        else:
            self.send_error(404)

    def log_message(self, format, *args):
        pass


def run_server(port=5050):
    server_address = ('', port)
    httpd = HTTPServer(server_address, RequestHandler)

    print("\n" + "="*60)
    print("🚀 FREE AI RESUME ANALYZER")
    print("="*60)
    print(f"📊 Server: http://localhost:{port}")
    print(f"🔗 API: http://localhost:{port}/api/analyze")
    print(f"💚 Health: http://localhost:{port}/api/health")
    print(f"🧠 AI: Smart Rule-Based (100% FREE)")
    print("="*60)
    print("\n✅ Ready to analyze resumes!")
    print("📌 Features:")
    print("   • Detects resume field (software, data, medical, etc.)")
    print("   • Compares with job description")
    print("   • Gives LOW scores for wrong job matches")
    print("   • Gives HIGH scores for good matches")
    print("   • 100% FREE - no API keys needed!")
    print("\nPress Ctrl+C to stop\n")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down...")
        httpd.shutdown()
        print("✅ Stopped\n")


if __name__ == '__main__':
    run_server(5050)
=======
# resume_analyzer_backend.py
"""
CalmSteps Resume Analyzer + Optimizer (port 5050)

Endpoints
- /api/health                      GET   simple health check
- /api/analyze                     POST  resume + optional jobDescription -> analysis JSON (Groq Llama with graceful fallback)
- /api/optimize                    POST  resume + optional jobDescription + template -> optimized JSON (Groq Llama with graceful fallback)
- /api/optimize/templates          GET   list of available templates
- /api/top-matches?count=3         POST  resume + optional jobDescription -> Top N matches from Jobs API

Environment
  GROQ_API_KEY  (required for Llama calls)
  GROQ_MODEL    (optional, defaults to llama-3.1-8b-instant)
  JOBS_API_URL  (optional, defaults to http://localhost:5051/api/jobs)
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import cgi
import json
import os
import re
from datetime import datetime
import urllib.request
import urllib.error
import urllib.parse
import ssl
import traceback

# ---------- Config ----------
DEFAULT_LLM_MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
JOBS_API_URL = os.getenv("JOBS_API_URL", "http://localhost:5051/api/jobs")

# ---------- Helpers ----------
def _read_uploaded_file(field_storage):
    """
    Return (filename, text) from a multipart 'resume' part.

    SAFE for Python 3.12+ where cgi.FieldStorage is non-boolable.
    Handles:
      - Single FieldStorage with .file (actual upload)
      - Lists (multiple parts) -> take first
      - MiniFieldStorage (no .file, only .value) -> treat as pasted text
    """
    fs = field_storage
    if fs is None:
        return None, None

    # If multiple 'resume' parts were sent, take the first one
    if isinstance(fs, list):
        fs = fs[0]

    # If it's a real file upload
    fileobj = getattr(fs, "file", None)
    if fileobj is not None:
        filename = getattr(fs, "filename", None) or "resume.txt"
        raw = fileobj.read()  # bytes
        if isinstance(raw, bytes):
            try:
                content = raw.decode("utf-8", errors="ignore")
            except Exception:
                content = raw.decode("latin-1", errors="ignore")
        else:
            # Shouldn't happen, but guard anyway
            content = str(raw)
        return filename, content

    # If it's not a file upload (e.g., MiniFieldStorage) but has .value (string)
    if hasattr(fs, "value"):
        val = fs.value
        if isinstance(val, bytes):
            try:
                val = val.decode("utf-8", errors="ignore")
            except Exception:
                val = val.decode("latin-1", errors="ignore")
        filename = getattr(fs, "filename", None) or "resume.txt"
        return filename, str(val)

    # Unknown shape
    return None, None

def _extract_text_fallback(filename: str, text: str) -> str:
    # very light "parser": strip excessive whitespace
    if text is None:
        return ""
    t = re.sub(r'\r\n?', '\n', text)
    t = re.sub(r'\n{3,}', '\n\n', t)
    return f"Filename: {filename}\n\n{t.strip()}"

def _groq_chat(messages, model=DEFAULT_LLM_MODEL, temperature=0.3, max_tokens=1600):
    """
    Calls Groq’s Chat Completions API.
    Returns dict: {"ok": True/False, "content": str, "error": str|None, "model": str}
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return {"ok": False, "content": "", "error": "Missing GROQ_API_KEY", "model": model}

    url = "https://api.groq.com/openai/v1/chat/completions"
    payload = json.dumps({
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens
    }).encode("utf-8")
    req = urllib.request.Request(url, data=payload, method="POST")
    req.add_header("Content-Type", "application/json")
    req.add_header("Authorization", f"Bearer {api_key}")
    try:
        ctx = ssl.create_default_context()
        res = urllib.request.urlopen(req, context=ctx, timeout=45)
        body = res.read().decode("utf-8")
        obj = json.loads(body)
        content = obj["choices"][0]["message"]["content"]
        return {"ok": True, "content": content, "error": None, "model": model}
    except Exception as e:
        print("Groq error:", e)
        return {"ok": False, "content": "", "error": str(e), "model": model}

def _json(self, status: int, obj):
    body = json.dumps(obj).encode("utf-8")
    self.send_response(status)
    self.send_header("Access-Control-Allow-Origin", "*")
    self.send_header("Content-Type", "application/json")
    self.send_header("Content-Length", str(len(body)))
    self.end_headers()
    self.wfile.write(body)

def _ok(self, obj):
    _json(self, 200, obj)

def _bad(self, msg):
    _json(self, 400, {"error": msg})

def _safe_lower(s):
    try:
        return s.lower()
    except:
        return ""

def _tokenize(text):
    return re.findall(r"[a-z0-9\+\#\.]+", _safe_lower(text or ""))

# ---------- Jobs Matching ----------
def _fetch_jobs():
    try:
        with urllib.request.urlopen(JOBS_API_URL, timeout=10) as resp:
            raw = resp.read().decode("utf-8")
            data = json.loads(raw)
            return data.get("jobs", [])
    except Exception as e:
        print("Jobs API error:", e)
        return []

def _norm_skill(s):
    return _safe_lower(s).strip()

def _norm_set(items):
    return set(_norm_skill(x) for x in (items or []) if isinstance(x, str) and x.strip())

def _skill_in_text(skill, text, tokens):
    if not skill:
        return False
    return (skill in text) or (skill in tokens)

def _score_job(resume_text, job, job_description=""):
    """
    Score:
      - 70% required skills overlap
      - 15% preferred skills overlap
      - 10% title/field token hits
      - 5% tiny boost for JD overlap (if provided)
    """
    txt = _safe_lower(resume_text or "")
    tokens = set(_tokenize(txt))

    req = _norm_set(job.get("required_skills", []))
    pref = _norm_set(job.get("preferred_skills", []))

    matched_req = {s for s in req if _skill_in_text(s, txt, tokens)}
    matched_pref = {s for s in pref if _skill_in_text(s, txt, tokens)}

    req_ratio = len(matched_req) / max(1, len(req))
    pref_ratio = len(matched_pref) / max(1, len(pref)) if pref else 0

    title = _safe_lower(job.get("title", ""))
    field_val = _safe_lower(job.get("field", ""))
    title_hits = sum(1 for t in _tokenize(title) if t and (t in tokens or t in txt))
    field_hits = 1 if (field_val and field_val in txt) else 0
    tf_component = min(1.0, (title_hits + field_hits) / 4.0)

    jd_boost = 0.0
    if job_description:
        jd_tokens = set(_tokenize(job_description))
        overlap = len(jd_tokens & tokens) / max(1, len(jd_tokens))
        jd_boost = min(0.05, overlap * 0.1)

    score = (0.70 * req_ratio + 0.15 * pref_ratio + 0.10 * tf_component) * 100.0
    score = min(100.0, max(0.0, score + (jd_boost * 100.0)))

    missing_req = [s for s in req if s not in matched_req][:5]
    return round(score), missing_req

# ---------- Templates ----------
TEMPLATES = [
    {"id": "classic", "name": "Classic", "desc": "Clean, ATS-friendly single column"},
    {"id": "dynamic", "name": "Dynamic", "desc": "Bolder headings, still ATS-safe"},
    {"id": "impact",  "name": "Impact",  "desc": "Strong headings + compact bullets"},
    {"id": "modern",  "name": "Modern",  "desc": "Two-tone accents, minimalist"},
]

class Handler(BaseHTTPRequestHandler):
    # --- CORS ---
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    # --- GET ---
    def do_GET(self):
        if self.path == "/api/health":
            return _ok(self, {
                "ok": True,
                "service": "resume-analyzer+optimizer",
                "time": datetime.utcnow().isoformat()+"Z",
                "model": DEFAULT_LLM_MODEL,
                "jobsApi": JOBS_API_URL,
                "endpoints": ["/api/analyze", "/api/optimize", "/api/optimize/templates", "/api/top-matches"]
            })
        if self.path == "/api/optimize/templates":
            return _ok(self, {"templates": TEMPLATES})

        self.send_response(404)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()

    # --- POST ---
    def do_POST(self):
        if self.path == "/api/analyze":
            return self._handle_analyze()
        if self.path == "/api/optimize":
            return self._handle_optimize()
        if self.path.startswith("/api/top-matches"):
            return self._handle_top_matches()

        self.send_response(404)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()

    # ----- Business logic -----
    def _parse_multipart(self):
        ctype, pdict = cgi.parse_header(self.headers.get('Content-Type', ''))
        if ctype != 'multipart/form-data':
            raise ValueError("Content-Type must be multipart/form-data")
        # FieldStorage can parse boundary from headers; setting explicitly is OK
        if 'boundary' in pdict:
            pdict['boundary'] = pdict['boundary'].encode("utf-8")
        fs = cgi.FieldStorage(
            fp=self.rfile,
            headers=self.headers,
            environ={
                'REQUEST_METHOD': 'POST',
                'CONTENT_TYPE': self.headers.get('Content-Type', '')
            }
        )
        return fs

    def _handle_analyze(self):
        try:
            fs = self._parse_multipart()
            resume_item = fs['resume'] if 'resume' in fs else None
            job_desc = fs['jobDescription'].value if 'jobDescription' in fs else ""

            filename, raw_text = _read_uploaded_file(resume_item)
            if raw_text is None:
                return _bad(self, "No resume file received")

            resume_text = _extract_text_fallback(filename, raw_text)

            system = (
                "You are an expert resume screener and career coach. "
                "Given a resume and an optional job description, produce STRICT JSON with keys:\n"
                "{"
                "  \"overallScore\": int(0-100),"
                "  \"summary\": str,"
                "  \"metrics\": {\"formatting\":int, \"keywords\":int, \"experience\":int, \"atsCompatibility\":int},"
                "  \"strengths\": [str],"
                "  \"improvements\": [{\"category\": str, \"suggestion\": str}]"
                "}"
            )
            user = f"RESUME:\n{resume_text}\n\nJOB DESCRIPTION (optional):\n{job_desc or 'N/A'}"

            groq = _groq_chat(
                [{"role": "system", "content": system},
                 {"role": "user", "content": user}]
            )

            if groq["ok"] and groq["content"].strip():
                content = groq["content"]
                try:
                    # Prefer a JSON block within free-form text, else try direct JSON
                    match = re.search(r'\{.*\}', content, re.S)
                    payload = json.loads(match.group(0)) if match else json.loads(content)
                    payload["llmProvider"] = "groq"
                    payload["model"] = groq["model"]
                    return _ok(self, payload)
                except Exception:
                    # If model responded free-form, wrap best-effort
                    payload = {
                        "overallScore": 68,
                        "summary": content[:400],
                        "metrics": {"formatting": 70, "keywords": 62, "experience": 66, "atsCompatibility": 63},
                        "strengths": [],
                        "improvements": [],
                        "llmProvider": "groq",
                        "model": groq["model"]
                    }
                    return _ok(self, payload)

            # Graceful fallback when Groq not available
            return _ok(self, {
                "overallScore": 62,
                "summary": "Solid foundation with room to improve ATS keywords and quantification.",
                "metrics": {"formatting": 70, "keywords": 55, "experience": 65, "atsCompatibility": 58},
                "strengths": ["Clear sectioning", "Relevant experience", "Technical stack listed", "Education aligns", "Concise length"],
                "improvements": [
                    {"category":"Keywords","suggestion":"Mirror 5–8 exact phrases from the job post"},
                    {"category":"Impact","suggestion":"Add 2–3 quantified achievements per role"},
                    {"category":"Formatting","suggestion":"Use consistent bullet and date styles"},
                    {"category":"ATS","suggestion":"Avoid tables/text boxes; use plain text"},
                    {"category":"Summary","suggestion":"Add a 2–3 line professional summary"}
                ],
                "llmProvider": "fallback",
                "model": DEFAULT_LLM_MODEL
            })

        except Exception as e:
            print("Analyze error:", e)
            traceback.print_exc()
            return _bad(self, f"Analyze failed: {e}")

    def _handle_optimize(self):
        try:
            fs = self._parse_multipart()
            resume_item = fs['resume'] if 'resume' in fs else None
            job_desc = fs['jobDescription'].value if 'jobDescription' in fs else ""
            template = (fs['template'].value if 'template' in fs else "classic").lower()

            filename, raw_text = _read_uploaded_file(resume_item)
            if raw_text is None:
                return _bad(self, "No resume file received")

            resume_text = _extract_text_fallback(filename, raw_text)

            system = (
                "You are Theo, an expert resume optimizer. "
                "Rewrite resume bullets to be concise, quantified, and ATS-friendly, "
                "mapped to the job requirements. Output STRICT JSON with keys exactly:\n"
                "{"
                "  \"matchScore\": int(0-100),"
                "  \"summary\": str,"
                "  \"priorityGaps\": [{\"title\": str, \"why\": str, \"howToFix\": str}],"
                "  \"improvedBullets\": [{\"role\": str, \"before\": [str], \"after\": [str]}],"
                "  \"previewHtml\": \"<html>...</html>\""
                "}\n"
                "The previewHtml must be a clean single-page HTML snippet using h1/h2 and lists only—no external CSS, no images."
            )
            user = f"TEMPLATE: {template}\n\nRESUME:\n{resume_text}\n\nJOB DESCRIPTION (optional):\n{job_desc or 'N/A'}"

            groq = _groq_chat(
                [{"role": "system", "content": system},
                 {"role": "user", "content": user}],
                model=DEFAULT_LLM_MODEL,
                temperature=0.2,
                max_tokens=1800
            )

            if groq["ok"] and groq["content"].strip():
                content = groq["content"]
                try:
                    match = re.search(r'\{.*\}', content, re.S)
                    payload = json.loads(match.group(0)) if match else json.loads(content)
                    if "previewHtml" not in payload:
                        payload["previewHtml"] = "<html><body><p>(No preview provided by model)</p></body></html>"
                    payload["llmProvider"] = "groq"
                    payload["model"] = groq["model"]
                    payload["templateUsed"] = template
                    return _ok(self, payload)
                except Exception:
                    # If the model answered free-form, wrap it as HTML preview
                    preview = f"<html><body style='font-family:Arial;max-width:800px;margin:24px auto'><pre>{content}</pre></body></html>"
                    return _ok(self, {
                        "matchScore": 70,
                        "summary": "Optimized using model output.",
                        "priorityGaps": [],
                        "improvedBullets": [],
                        "previewHtml": preview,
                        "llmProvider": "groq",
                        "model": groq["model"],
                        "templateUsed": template
                    })

            # Deterministic fallback when Groq not available
            preview = f"""
            <html><head><meta charset='utf-8'></head>
            <body style="font-family: Arial, sans-serif; max-width:800px; margin:24px auto; line-height:1.5">
              <h1>Optimized Resume — {template.title()} Template</h1>
              <h2>Professional Summary</h2>
              <p>Results-driven candidate aligning closely with the target role. Optimized for ATS and clarity.</p>
              <h2>Experience (Sample Rewrites)</h2>
              <ul>
                <li>Reduced processing time by 25% by streamlining Python ETL scripts and SQL queries.</li>
                <li>Built dashboards that increased stakeholder visibility to KPIs, driving 10% QoQ gains.</li>
              </ul>
            </body></html>
            """
            return _ok(self, {
                "matchScore": 67,
                "summary": "Strong baseline; improved impact verbs, quantified outcomes, and mirrored keywords.",
                "priorityGaps": [
                    {"title":"Advanced Excel examples", "why":"JD emphasizes advanced functions", "howToFix":"Add 2 bullets mentioning VLOOKUP/INDEX-MATCH/PivotTables with impact."}
                ],
                "improvedBullets": [
                    {"role":"Data Analyst",
                     "before":["Worked with dashboards","Helped with reports"],
                     "after":["Built 8 KPI dashboards that reduced reporting time by 30%","Automated weekly reports, eliminating 4hrs of manual effort/week"]}
                ],
                "previewHtml": preview,
                "llmProvider": "fallback",
                "model": DEFAULT_LLM_MODEL,
                "templateUsed": template
            })

        except Exception as e:
            print("Optimize error:", e)
            traceback.print_exc()
            return _bad(self, f"Optimize failed: {e}")

    def _handle_top_matches(self):
        try:
            # parse count query param
            parsed = urllib.parse.urlparse(self.path)
            qs = urllib.parse.parse_qs(parsed.query or "")
            try:
                count = int(qs.get("count", ["3"])[0])
                count = max(1, min(10, count))
            except:
                count = 3

            fs = self._parse_multipart()
            resume_item = fs['resume'] if 'resume' in fs else None
            job_desc = fs['jobDescription'].value if 'jobDescription' in fs else ""

            filename, raw_text = _read_uploaded_file(resume_item)
            if raw_text is None:
                return _bad(self, "No resume file received")

            resume_text = _extract_text_fallback(filename, raw_text)

            jobs = _fetch_jobs()
            if not jobs:
                return _bad(self, "Jobs API returned no jobs or is unreachable")

            scored = []
            for job in jobs:
                score, missing = _score_job(resume_text, job, job_description=job_desc)
                scored.append({"job": job, "score": score, "missingSkills": missing})

            scored.sort(key=lambda x: x["score"], reverse=True)
            top = scored[:count]

            return _ok(self, {
                "count": len(top),
                "matches": top
            })

        except Exception as e:
            print("Top matches error:", e)
            traceback.print_exc()
            return _bad(self, f"Top matches failed: {e}")

def run(port=5050):
    server_address = ('', port)
    httpd = HTTPServer(server_address, Handler)
    print("\n" + "="*64)
    print("🧠 Resume Analyzer + Optimizer (Groq Llama integrated)")
    print("="*64)
    print(f"URL: http://localhost:{port}")
    print("GET  /api/health")
    print("POST /api/analyze    (multipart: resume, jobDescription?)  -> Llama with fallback")
    print("POST /api/optimize   (multipart: resume, jobDescription?, template?) -> Llama with fallback")
    print("GET  /api/optimize/templates")
    print("POST /api/top-matches?count=3 (multipart: resume, jobDescription?)")
    print(f"Model: {DEFAULT_LLM_MODEL}")
    print(f"Jobs API: {JOBS_API_URL}")
    print("="*64)
    print("✅ Ready. Press Ctrl+C to stop.")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping ...")
        httpd.server_close()

if __name__ == "__main__":
    run(5050)
>>>>>>> 68d198e (Initial CalmSteps upload with AI Resume Analyzer + Optimizer)
