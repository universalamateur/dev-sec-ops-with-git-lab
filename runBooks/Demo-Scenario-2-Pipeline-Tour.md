# Demo Scenario 2: Full DevSecOps Pipeline Tour

**Duration**: 15-20 minutes
**Audience**: Developers, DevOps engineers, security teams
**Prerequisites**: GitLab Ultimate license, project access

---

## Demo Story

> "Watch how GitLab's integrated DevSecOps platform catches security vulnerabilities, code quality issues, and container problems—all in a single pipeline run triggered by a simple code change."

---

## Pre-Demo Checklist

- [ ] Ensure you're on the `main` branch and it's clean
- [ ] Have the GitLab project open in a browser tab
- [ ] Have VS Code or terminal ready for the code change
- [ ] Verify the last pipeline on `main` is green (status: success)

---

## Step-by-Step Implementation

### Step 1: Create a Feature Branch (1-2 min)

**Terminal commands:**
```bash
# Ensure you're on main and up to date
git checkout main
git pull origin main

# Create a demo branch with timestamp for uniqueness
git checkout -b demo/pipeline-tour-$(date +%Y%m%d-%H%M)
```

**What to say:**
> "Let's simulate a developer making a routine code change. I'll create a feature branch following our naming convention."

---

### Step 2: Make a Small Code Change (2 min)

**Option A: Add a demo comment (safest)**

Edit `app.py` around line 8, add after the docstring:
```python
# Demo change: Pipeline tour demonstration - [YOUR DATE]
# This comment triggers a full security scan pipeline
```

**Option B: Add a new route (more visual)**

Add before the last route in `app.py`:
```python
@app.route('/demo-health')
def demo_health():
    """Health check endpoint added during pipeline demo."""
    return {'status': 'healthy', 'demo': True, 'timestamp': datetime.datetime.now().isoformat()}
```

**Terminal commands:**
```bash
# Stage and commit the change
git add app.py
git commit -m "demo: Add pipeline tour demonstration change

This commit demonstrates GitLab's full DevSecOps pipeline including:
- SAST scanning for application vulnerabilities
- Secret detection for hardcoded credentials
- Dependency scanning for CVEs in packages
- Container scanning for image vulnerabilities
- Code quality analysis with flake8

🎓 Educational demo commit"
```

**What to say:**
> "I'm making a simple change—just adding a comment. But watch what happens: GitLab will run 6 security scanners in parallel, build a container, run tests, and deploy a review app."

---

### Step 3: Push and Create Merge Request (2 min)

**Terminal commands:**
```bash
# Push the branch
git push -u origin HEAD

# Create MR using glab CLI (or use GitLab UI)
glab mr create \
  --title "demo: Pipeline tour demonstration" \
  --description "## Demo Merge Request

This MR demonstrates GitLab's integrated DevSecOps capabilities:

### What to Watch
1. ⏱️ **Parallel Execution**: 6 security scanners run simultaneously
2. 🔒 **Security Widget**: Vulnerabilities appear in MR overview
3. 📦 **Container Scan**: Image analyzed for OS vulnerabilities
4. 📚 **Dependency Scan**: Python packages checked for CVEs
5. 🔑 **Secret Detection**: Hardcoded credentials flagged
6. ✨ **Code Quality**: Flake8 violations displayed
7. 🌐 **Review App**: Pages deployment for preview

### Expected Findings
- SAST: Command Injection, SQL Injection, Path Traversal, XSS
- Secrets: AWS credentials (intentional demo)
- Dependencies: Pillow, PyYAML, urllib3 CVEs
- Container: Root user, debug mode warnings
- Code Quality: E711, E712, F841, E101, C901 violations

---
🎓 *Educational demo - vulnerabilities are intentional*" \
  --assignee @me \
  --label "demo"
```

**What to say:**
> "Now I push and create a merge request. Notice the MR description documents what we expect to find—this is a best practice for demo environments."

---

### Step 4: Watch the Pipeline Execute (3-5 min)

**Navigate to**: `Project → CI/CD → Pipelines` or click pipeline link in MR

**Key points to highlight:**

| Stage | Jobs to Show | What to Say |
|-------|-------------|-------------|
| **🛠 build** | `image:build` | "Buildah creates an OCI-compliant container image" |
| **❄️ Security** | All 6 scanners | "Look—6 security jobs running in parallel. No waiting!" |
| **🚂 test** | `Functional:tests` | "Our 33 tests run with 95% code coverage" |
| **🐍 deploy** | `create-pages-review-app` | "A review app deploys automatically for this MR" |

**Timeline callout:**
> "The entire pipeline takes about 3-4 minutes. In a traditional setup, running these scans sequentially could take 15-20 minutes."

---

### Step 5: Review Security Widget in MR (3 min)

**Navigate to**: The Merge Request → Overview tab

**What to show:**

1. **Security scan results summary** (top of MR)
   - Click "Security" tab or scroll to security widget
   - Show vulnerability count by severity

2. **Expand individual findings:**
   ```
   Critical: 2 (Pillow, PyYAML CVEs)
   High: 3 (Command Injection, SQL Injection, Secret)
   Medium: 2 (Path Traversal, urllib3)
   Low: 1 (XSS)
   ```

**What to say:**
> "The security widget gives developers immediate feedback right in the MR. No need to switch tools or wait for a separate security review."

---

### Step 6: Deep Dive - Container Scanning (2 min)

**Navigate to**: `Project → Secure → Vulnerability Report → Container` or click in MR

**What to show:**
- Image name: `registry.gitlab.com/.../devsecops-app:sha`
- OS-level vulnerabilities from base image
- Remediation suggestions (update base image)

**Key talking points:**
> "Container scanning analyzes the built image—not just the Dockerfile. It finds vulnerabilities in the OS packages, Python runtime, and dependencies baked into the image."

**Show the Dockerfile issue:**
> "Notice it flagged running as root. This is a security anti-pattern we intentionally left for the demo."

---

### Step 7: Deep Dive - Dependency Scanning (2 min)

**Navigate to**: `Project → Secure → Vulnerability Report → Dependency`

**What to show:**

| Package | CVE | Severity | What to Say |
|---------|-----|----------|-------------|
| `Pillow==10.0.0` | CVE-2023-50447 | Critical | "Arbitrary code execution in image processing" |
| `PyYAML==5.3.1` | CVE-2020-14343 | Critical | "Unsafe YAML loading can run arbitrary code" |
| `urllib3==1.26.11` | CVE-2023-43804 | Medium | "Cookie headers can leak sensitive data" |

**What to say:**
> "GitLab doesn't just list CVEs—it shows which packages are affected and links to remediation. With Static Reachability Analysis, it can even tell you if the vulnerable code path is actually used."

---

### Step 8: Deep Dive - Code Quality (2 min)

**Navigate to**: MR → "Code Quality" tab (or Changes tab with quality annotations)

**What to show:**
- Flake8 violations inline with code
- Severity levels (blocker, major, minor)
- Link to rule documentation

**Example violations to highlight:**
```
E711: comparison to None should be 'if cond is None:'
E712: comparison to True should be 'if cond is True:' or 'if cond:'
F841: local variable 'unused_var' is assigned but never used
C901: function is too complex (cyclomatic complexity > 10)
```

**What to say:**
> "Code quality isn't just style—these patterns can hide bugs. E712 comparisons can behave unexpectedly with truthy objects, and F841 often indicates logic errors."

---

### Step 9: Show Review App Deployment (1 min)

**Navigate to**: MR → "Review App" button (environment badge) or Deployments

**What to show:**
- Click the review app URL
- Show the live preview of the application
- Point out the MR-specific URL path: `/-/mr-{MR_IID}/`

**What to say:**
> "Every merge request gets its own preview environment. Stakeholders can review changes without pulling code locally. When the MR closes, the review app is automatically cleaned up."

---

## Demo Wrap-Up (1 min)

**Summary slide points:**

✅ **One Pipeline** - Build, test, scan, deploy in unified workflow
✅ **Shift Left** - Security feedback at development time, not after
✅ **Developer Experience** - Everything visible in the MR, no tool switching
✅ **Automation** - No manual security reviews for common vulnerabilities
✅ **Compliance** - Audit trail of all security scans per commit

**Closing statement:**
> "What you just saw would traditionally require 5-6 separate tools, multiple dashboards, and significant integration effort. GitLab Ultimate provides this out of the box—configured with just a few lines of YAML."

---

## Post-Demo Cleanup

```bash
# Option 1: Close MR without merging (preserves for future demos)
glab mr close

# Option 2: Delete branch entirely
git checkout main
git branch -D demo/pipeline-tour-*
git push origin --delete demo/pipeline-tour-*
```

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Pipeline stuck on "pending" | Check runner availability in Admin → Runners |
| Security scans show 0 findings | Verify `GITLAB_ADVANCED_SAST_ENABLED: "true"` in CI |
| Review app not deploying | Check Pages settings in Settings → Pages |
| Flake8 job fails (red) | Expected—set to `allow_failure: true` in `.gitlab-ci.yml` |

---

## Quick Reference - GitLab URLs

| Resource | Path |
|----------|------|
| Security Dashboard | `/-/security/vulnerability_report` |
| Pipeline | `/-/pipelines/{ID}` |
| MR Security Tab | `/-/merge_requests/{IID}` → Security |
| Code Quality | `/-/merge_requests/{IID}` → Code Quality |
| Review App | Click environment badge in MR |

---

*Last updated: December 2025*
