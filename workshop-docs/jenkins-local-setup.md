# Instructor Guide: Local Jenkins Setup, Mac Start/Stop & Filesystem Walkthrough

This guide covers starting/stopping your local **Jenkins LTS** server on macOS (`http://127.0.0.1:8080`) and touring the **`$JENKINS_HOME` filesystem layout** live during Day 2 Session 2.3 (`26MCPC504` Module 5).

---

## 1. Quick Start / Stop / Status on Your Mac (`brew services`)

Jenkins LTS is installed via Homebrew alongside `openjdk@21` (`$JENKINS_HOME` = `~/.jenkins`).

| Action | Command | Notes |
| :--- | :--- | :--- |
| **Start Jenkins (background)** | `brew services start jenkins-lts` | Runs on `http://127.0.0.1:8080` and survives reboots |
| **Stop Jenkins** | `brew services stop jenkins-lts` | Recommended after the workshop to free RAM & port `8080` |
| **Restart Jenkins** | `brew services restart jenkins-lts` | Use after installing or updating plugins |
| **Check Status** | `brew services list \| grep jenkins` | Should show `started` |
| **Check Port `8080`** | `lsof -i :8080` | Confirms Jenkins is listening (or finds conflicting process) |
| **View Logs** | `tail -f /opt/homebrew/var/log/jenkins-lts/jenkins-lts.log` | Helpful if startup fails or hangs |

### Alternative: Run in Foreground (No Background Service)
If you prefer running Jenkins only in an open terminal window (`Ctrl+C` to stop):
```bash
/opt/homebrew/opt/openjdk@21/bin/java \
  -Dmail.smtp.starttls.enable=true \
  -jar /opt/homebrew/opt/jenkins-lts/libexec/jenkins.war \
  --httpListenAddress=127.0.0.1 --httpPort=8080
```

---

## 2. Pipeline Job Configuration (`toss-the-coin`)
1. Open [http://127.0.0.1:8080](http://127.0.0.1:8080) and sign in.
2. Job name: `toss-the-coin` (Type: **Pipeline**).
3. Under **Pipeline → Definition**, **Pipeline script from SCM** → **Git**:
   - **Repository URL:** `https://github.com/palaniramkumar/devops-workshop.git`
   - **Branch Specifier:** `*/main`
   - **Script Path:** `Jenkinsfile`
4. Installed Plugins: `git`, `workflow-aggregator` (Pipeline & Stage View), `junit`, `htmlpublisher`, `ws-cleanup`.

---

## 3. Live Classroom Filesystem Tour (`$JENKINS_HOME`)
During Day 2 Activity 08, run the inspection script in a terminal on the projector to teach **Jenkins filesystem layout**:

```bash
./activities/08-day2-jenkins-filesystem/inspect_jenkins_home.sh
```

Or run individual commands:
```bash
ls -la ~/.jenkins
head -n 20 ~/.jenkins/config.xml
ls ~/.jenkins/plugins | grep -E "git|junit|workflow|html"
ls -la ~/.jenkins/jobs/toss-the-coin/builds/1/
head -n 25 ~/.jenkins/jobs/toss-the-coin/builds/1/junitResult.xml
ls -la ~/.jenkins/workspace/toss-the-coin/
```

**Talking Point for Students:**
*"Notice how `workspace/` is where Jenkins clones your code and runs `pytest`, while `builds/1/` permanently stores the console `log`, `junitResult.xml`, and your packaged `dist/*.zip` artifact!"*
