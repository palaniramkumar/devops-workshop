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

## 2. Pipeline Jobs Configuration
1. Open [http://127.0.0.1:8080](http://127.0.0.1:8080) and sign in (`admin` / `admin`).
2. **Main Job — `toss-the-coin`** (Type: **Pipeline**, tracks `*/main`):
   - **Repository URL:** `https://github.com/palaniramkumar/devops-workshop.git`
   - **Branch Specifier:** `*/main`
   - **Script Path:** `Jenkinsfile`
3. **Bug Demo Job — `toss-the-coin-bugfix-demo`** (Type: **Pipeline**, tracks `*/demo/live-bugfix-pr`):
   - Pre-staged with Build `#1` failing 3 JUnit tests (`ZeroDivisionError`) so students can compare a **Green `main`** pipeline vs a **Red failing PR** pipeline right on the Jenkins dashboard!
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

---

## 4. Installed Jenkins Plugins Inventory (Jenkins LTS `2.580.3`)

During this local setup, **5 top-level plugins** were installed explicitly via Jenkins CLI, which resolved and deployed **71 total plugins** into `~/.jenkins/plugins/`:

```bash
# Exact CLI command used to reproduce this plugin set:
java -jar /tmp/jenkins-cli.jar -s http://127.0.0.1:8080 -webSocket -auth admin:<PASS> \
  install-plugin git workflow-aggregator junit htmlpublisher ws-cleanup -deploy
```

### Top-Level Plugins Installed Manually

| Plugin ID | Display Name | Installed Version | Workshop / Syllabus Purpose (`26MCPC504` Module 5) |
| :--- | :--- | :--- | :--- |
| `git` | Git plugin | `5.11.0` | Clones the GitHub repo (`Pipeline script from SCM`) and tracks commits/branches |
| `workflow-aggregator` | Pipeline | `608.v67378e9d3db_1` | Enables Declarative `Jenkinsfile` pipelines, Stage View, and Groovy steps |
| `junit` | JUnit Plugin | `1458.1460.vd53b_087eeb_2c` | Parses `reports/junit.xml` from `pytest` into Test Result & Pass/Fail trend graphs |
| `htmlpublisher` | HTML Publisher plugin | `429` | Publishes HTML reports such as `htmlcov/` on build pages |
| `ws-cleanup` | Workspace Cleanup Plugin | `0.49` | Cleans `workspace/` directories between builds when needed |

### Full Deployed Plugin & Dependency Inventory (71 Plugins)

<details>
<summary>Click to expand all 71 plugins & exact versions installed in <code>~/.jenkins/plugins/</code></summary>

| Plugin ID | Display Name | Version |
| :--- | :--- | :--- |
| `antisamy-markup-formatter` | OWASP Markup Formatter Plugin | `173.v680e3a_b_69ff3` |
| `apache-httpcomponents-client-4-api` | Apache HttpComponents Client 4.x API Plugin | `4.5.14-269.vfa_2321039a_83` |
| `asm-api` | ASM API Plugin | `9.11.1-226.vff833a_e4c58e` |
| `bootstrap5-api` | Bootstrap 5 API Plugin | `5.3.9-1156.va_4c7fef67c56` |
| `bouncycastle-api` | bouncycastle API Plugin | `2.30.1.87-312.v7904f076cdfd` |
| `branch-api` | Branch API Plugin | `2.1303.v9f3b_95dc329d` |
| `caffeine-api` | Caffeine API Plugin | `3.3.1-214.v18eb_56b_34920` |
| `checks-api` | Checks API plugin | `441.v54e82638ca_71` |
| `cloudbees-folder` | Folders Plugin | `6.1107.v31f8955765c8` |
| `commons-lang3-api` | commons-lang3 v3.x Jenkins API Plugin | `3.21.0-122.v6a_ea_4fd34049` |
| `commons-text-api` | commons-text API Plugin | `1.15.0-218.va_61573470393` |
| `credentials` | Credentials Plugin | `1521.v1e4763284417` |
| `credentials-binding` | Credentials Binding Plugin | `728.v902a_273b_8947` |
| `display-url-api` | Display URL API | `2.226.vff1391f4a_9c4` |
| `durable-task` | Durable Task Plugin | `686.v80ff80875b_82` |
| `echarts-api` | ECharts API Plugin | `6.1.0-1321.v86c4c5114494` |
| `font-awesome-api` | Font Awesome API Plugin | `7.3.1-1013.v0835a_879ec6d` |
| `git` | Git plugin | `5.11.0` |
| `git-client` | Git client plugin | `6.7.1` |
| `gson-api` | Gson API Plugin | `2.15.0-212.v085f60a_8093b_` |
| `htmlpublisher` | HTML Publisher plugin | `429` |
| `instance-identity` | Instance Identity | `203.v15e81a_1b_7a_38` |
| `ionicons-api` | Ionicons API | `94.vcc3065403257` |
| `jackson-annotations2-api` | Jackson Annotations 2 API Plugin | `2.23-28.v3db_d0f5f2387` |
| `jackson2-api` | Jackson 2 API Plugin | `2.22.4-449.v4ee9f4ec4123` |
| `jackson3-api` | Jackson 3 API Plugin | `3.3.0-106.v7fce5d2b_e547` |
| `jakarta-activation-api` | Jakarta Activation API | `2.1.4-1` |
| `jakarta-mail-api` | Jakarta Mail API | `2.1.5-1` |
| `jakarta-xml-bind-api` | Jakarta XML Binding API | `4.0.9-19.v2b_a_5b_44d9a_1c` |
| `javax-activation-api` | JavaBeans Activation Framework (JAF) API | `1.2.0-8` |
| `jaxb` | JAXB plugin | `2.3.9-143.v5979df3304e6` |
| `joda-time-api` | Joda Time API Plugin | `2.15.1-211.ve499f52b_da_33` |
| `jquery3-api` | JQuery3 API Plugin | `3.8.0-763.vde263c2767db_` |
| `json-api` | JSON API Plugin | `20260814-226.v20f9685d642c` |
| `junit` | JUnit Plugin | `1458.1460.vd53b_087eeb_2c` |
| `mailer` | Mailer Plugin | `534.v1b_36f5864073` |
| `matrix-project` | Matrix Project Plugin | `954.v656d2cf610c4` |
| `mina-sshd-api-common` | Mina SSHD API :: Common | `2.20.1-199.v8ce76b_c93542` |
| `mina-sshd-api-core` | Mina SSHD API :: Core | `2.20.1-199.v8ce76b_c93542` |
| `pipeline-build-step` | Pipeline: Build Step | `609.v509153b_3e9ed` |
| `pipeline-groovy-lib` | Pipeline: Groovy Libraries | `822.vc95f70dea_db_7` |
| `pipeline-input-step` | Pipeline: Input Step | `568.v0c9db_2652741` |
| `pipeline-milestone-step` | Pipeline: Milestone Step | `152.v6e22b_8cfc66c` |
| `pipeline-model-api` | Pipeline: Model API | `2.2293.v6e7193cec599` |
| `pipeline-model-definition` | Pipeline: Declarative | `2.2293.v6e7193cec599` |
| `pipeline-model-extensions` | Pipeline: Declarative Extension Points API | `2.2293.v6e7193cec599` |
| `pipeline-stage-step` | Pipeline: Stage Step | `345.va_96187909426` |
| `pipeline-stage-tags-metadata` | Pipeline: Stage Tags Metadata | `2.2293.v6e7193cec599` |
| `plain-credentials` | Plain Credentials Plugin | `199.v9f8e1f741799` |
| `plugin-util-api` | Plugin Utilities API Plugin | `7.1403.vd380b_c42e90c` |
| `prism-api` | Prism API Plugin | `1.30.0-830.v51e96b_cd8df4` |
| `resource-disposer` | Resource Disposer Plugin | `0.25` |
| `scm-api` | SCM API Plugin | `732.v830c71a_cfed3` |
| `script-security` | Script Security Plugin | `1436.1438.v3dc5ef7d16f2` |
| `snakeyaml-api` | SnakeYAML API Plugin | `2.7-152.vc672728cf536` |
| `snakeyaml-engine-api` | SnakeYAML Engine API Plugin | `3.2-18.v885ed7ff698f` |
| `ssh-credentials` | SSH Credentials Plugin | `372.va_250881b_08cd` |
| `structs` | Structs Plugin | `362.va_b_695ef4fdf9` |
| `variant` | Variant Plugin | `70.va_d9f17f859e0` |
| `woodstox-core-api` | Woodstox Core API Plugin | `7.3.0-16.v017f30ed004c` |
| `workflow-aggregator` | Pipeline | `608.v67378e9d3db_1` |
| `workflow-api` | Pipeline: API | `1429.v7a_1b_efb_a_f7c5` |
| `workflow-basic-steps` | Pipeline: Basic Steps | `1129.v60e3c7e6654d` |
| `workflow-cps` | Pipeline: Groovy | `4403.4405.va_b_cdb_b_d0b_89f` |
| `workflow-durable-task-step` | Pipeline: Nodes and Processes | `1479.v56e587f413a_7` |
| `workflow-job` | Pipeline: Job | `1624.ve973eb_34e031` |
| `workflow-multibranch` | Pipeline: Multibranch | `842.v3a_b_59b_57b_e6e` |
| `workflow-scm-step` | Pipeline: SCM Step | `487.v41313a_96b_65d` |
| `workflow-step-api` | Pipeline: Step API | `730.vdc9cb_b_1ea_43a_` |
| `workflow-support` | Pipeline: Supporting APIs | `1035.v6a_23b_e298a_5d` |
| `ws-cleanup` | Workspace Cleanup Plugin | `0.49` |

</details>
