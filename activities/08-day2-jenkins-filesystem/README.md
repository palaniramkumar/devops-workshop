# Activity 08 (Day 2): Jenkins Build Server, Plugins & Filesystem Layout

**Duration:** ~50 mins (Block 2.3)  
**Syllabus Link:** Module 5 (`CO5`) — Building the Code: Jenkins build server, Jenkins plugins, Jenkins filesystem layout

---

## Prerequisites (Start Jenkins on Your Mac)
```bash
brew services start jenkins-lts
```
Open [http://127.0.0.1:8080](http://127.0.0.1:8080) (see [jenkins-local-setup.md](../../workshop-docs/jenkins-local-setup.md) for stop/restart/logs commands).

## Step-by-Step Instructions
1. Open `Jenkinsfile` at repo root and compare each stage with `.github/workflows/ci.yml`:
   - `1. Checkout SCM`
   - `2. Setup & Lint`
   - `3. Automated Tests (JUnit XML) & Coverage Gate`
   - `4. Package Release (CD Simulation)`
   - `post { always { junit 'reports/junit.xml'; archiveArtifacts ... } }`
2. In Jenkins UI, click **Build Now**, show **Stage View**, and click **Test Result** (powered by the **JUnit Plugin**!).
3. Tour **Manage Jenkins → Plugins → Installed plugins** (highlight `Git`, `Pipeline`, `JUnit`, `HTML Publisher`, and `Workspace Cleanup`—see full 71-plugin inventory in [jenkins-local-setup.md](../../workshop-docs/jenkins-local-setup.md#4-installed-jenkins-plugins-inventory-jenkins-lts-25803)).
4. Run the live filesystem inspection script on the projector:
   ```bash
   ./activities/08-day2-jenkins-filesystem/inspect_jenkins_home.sh
   ```
   Show students `$JENKINS_HOME/config.xml`, `plugins/`, `jobs/toss-the-coin/builds/`, `junitResult.xml`, and `workspace/`.
