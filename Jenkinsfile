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

    stage('API Test') {
      steps {
        catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
            sh '''
              docker-compose down -v --remove-orphans
              rm -rf allure-results
              mkdir -p allure-results
              
              # API Tests 시작
              docker-compose up --build --exit-code-from api-test api-test
            '''
        }
      }
    }

    stage('E2E Test') {
      steps {
        sh '''
          # E2E Tests 시작
          docker-compose up --build --exit-code-from e2e-test e2e-test
        '''
      }
    }
  }

  post {
    always {
      sh 'docker-compose down -v --remove-orphans'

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
