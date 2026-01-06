pipeline {
  agent any
  options { timestamps() }

  stages {

    stage('Checkout') {
      steps { checkout scm }
    }

    stage('Prepare .env') {
      steps {
        withCredentials([
          string(credentialsId: 'ECI_ID', variable: 'ID'),
          string(credentialsId: 'ECI_PASSWORD', variable: 'PW'),
          string(credentialsId: 'ZONE_ID', variable: 'ZONE_ID'),
          string(credentialsId: 'API_BASE_URL', variable: 'API_BASE_URL'),
        ]) {
          script {
            writeFile file: '.env',
            text: "ECI_ID=${ID}\nECI_PASSWORD=${PW}\nZONE_ID=${ZONE_ID}\nAPI_BASE_URL=${API_BASE_URL}\n"
          }
        }
      }
    }

    stage('Install') {
      steps {
        sh '''
          set -e
          python3 -m venv .venv
          . .venv/bin/activate
          pip install --upgrade pip
          pip install -r requirements.txt pytest-html pytest-timeout
          mkdir -p reports screenshots logs allure-results
        '''
      }
    }

    stage('API Test') {
      steps {
        catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
          sh '''
            set -e
            . .venv/bin/activate
            # Load env vars
            export $(grep -v '^#' .env | xargs -r)
            
            # Run API Tests
            pytest -vv --disable-warnings -r fE tests/api \
              --html=reports/api-report.html \
              --self-contained-html \
              --durations=0 \
              --alluredir=allure-results
          '''
        }
      }
    }
    
    stage('E2E Test') {
      steps {
        sh '''
          set -e
          . .venv/bin/activate
          # Load env vars
          export $(grep -v '^#' .env | xargs -r)
          
          # E2E Environment Config
          export HEADLESS=true
          # assume chrome/driver are in path or use default
          
          # Run E2E Tests
          pytest -vv --disable-warnings -r fE tests/e2e \
            --html=reports/e2e-report.html \
            --self-contained-html \
            --durations=0 \
            --alluredir=allure-results
        '''
      }
    }
  }

  post {
    always {
        allure([
            includeProperties: false,
            jdk: '',
            results: [[path: 'allure-results']]
        ])

        publishHTML(target: [
            reportDir: 'reports',
            reportFiles: 'api-report.html, e2e-report.html',
            reportName: 'Pytest HTML Report',
            allowMissing: true,
            alwaysLinkToLastBuild: true,
            keepAll: true
        ])

      junit testResults: 'reports/**/*.xml', allowEmptyResults: true

      archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**',
                       fingerprint: true,
                       allowEmptyArchive: true
    }
  }
}
