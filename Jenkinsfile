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
          string(credentialsId: 'ECI_PASSWORD', variable: 'PW')
        ]) {
          script {
            writeFile file: '.env',
            text: "ECI_ID=${ID}\nECI_PASSWORD=${PW}\n"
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
          mkdir -p reports screenshots logs
        '''
      }
    }

    stage('Test') {
      steps {
        sh '''
          set -e
          . .venv/bin/activate
          export $(grep -v '^#' .env | xargs -r)
          rm -rf allure-results
          mkdir -p reports allure-results
          pytest -vv --disable-warnings -r fE tests/api \
            --html=reports/pytest-report.html \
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
            reportFiles: 'pytest-report.html',
            reportName: 'Pytest HTML Report',
            allowMissing: false,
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
