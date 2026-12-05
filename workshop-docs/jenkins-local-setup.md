# Instructor Guide: Local Jenkins Setup & Filesystem Walkthrough (macOS)

This guide helps you launch a local **Jenkins** server on your Mac before Day 2 Session 2.3 so you can run the `Jenkinsfile` live and show students the real **`$JENKINS_HOME` filesystem layout** from Module 5 of `26MCPC504`.

---

## 1. Java Compatibility Note (Important on This Mac!)
Your machine currently has **OpenJDK 25.0.1** installed at `/usr/bin/java`.
Jenkins LTS officially supports **Java 17 and Java 21**. You have two clean options:

### Option A (Fastest — Run `jenkins.war` directly with Java 25 flag)
Download the latest Jenkins LTS `.war` file from [https://www.jenkins.io/download/](https://www.jenkins.io/download/) (e.g. `~/Downloads/jenkins.war`) and start it with `--enable-future-java`:
```bash
java -jar ~/Downloads/jenkins.war --enable-future-java --httpPort=8080
```

### Option B (Recommended for maximum plugin stability — Homebrew Java 21 + `jenkins-lts`)
```bash
brew install openjdk@21 jenkins-lts
export JAVA_HOME=$(/usr/libexec/java_home -v 21)
jenkins-lts --httpPort=8080
```

---

## 2. First-Time Jenkins Setup (Do Before Day 2 Morning)
1. Open [http://localhost:8080](http://localhost:8080).
2. Copy the initial admin password shown in the terminal (or `~/.jenkins/secrets/initialAdminPassword`).
3. Click **Install suggested plugins** (automatically installs **Git**, **Pipeline**, **JUnit**, and **Workspace Cleanup**!).
4. Optionally install **HTML Publisher** via **Manage Jenkins → Plugins → Available plugins** if you want embedded HTML coverage tabs.
5. Create your workshop job:
   - Click **New Item** → Name: `toss-the-coin` → Type: **Pipeline** → **OK**.
   - Under **Pipeline → Definition**, select **Pipeline script from SCM** → **Git**.
   - Set **Repository URL** to `https://github.com/palaniramkumar/devops-workshop.git` (or local path `file:///Users/ramkumar/Documents/workshop` for an offline demo!) and Branch `*/main`.
   - Set **Script Path** to `Jenkinsfile` → **Save**.
6. Click **Build Now** once before class so Build `#1` exists and the **Test Result Trend** chart populates!

---

## 3. Live Classroom Filesystem Tour (`$JENKINS_HOME`)
During Session 2.3, run these commands in a terminal on the projector to teach the exact syllabus topic **Jenkins filesystem layout**:

```bash
# Default JENKINS_HOME on macOS
ls -la ~/.jenkins

# 1. Global configuration & installed plugins (.jpi files)
head -n 20 ~/.jenkins/config.xml
ls ~/.jenkins/plugins | grep -E "git|junit|workflow"

# 2. Job definition & build history
ls -la ~/.jenkins/jobs/toss-the-coin/
ls -la ~/.jenkins/jobs/toss-the-coin/builds/

# 3. Inspect Build #1's parsed JUnit XML results & archived artifacts!
ls -la ~/.jenkins/jobs/toss-the-coin/builds/1/
head -n 30 ~/.jenkins/jobs/toss-the-coin/builds/1/junitResult.xml
ls -la ~/.jenkins/jobs/toss-the-coin/builds/1/archive/

# 4. Active Git checkout workspace
ls -la ~/.jenkins/workspace/toss-the-coin/
```

**Talking Point for Students:**
*"Notice how `workspace/` is where Jenkins clones your code and runs `pytest`, while `builds/1/` permanently stores the console `log`, `junitResult.xml`, and your packaged `dist/*.zip` artifact!"*
