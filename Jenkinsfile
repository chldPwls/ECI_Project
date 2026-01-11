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
            text: """ECI_ID=${ID}
ECI_PASSWORD=${PW}
ZONE_ID=${ZONE_ID}
API_BASE_URL=${API_BASE_URL}
"""
          }
        }
      }
    }

    stage('Run API Test') {
      steps {
        catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
          sh 'docker-compose up --build --abort-on-container-exit api-test'
          sh 'docker-compose run api-test pytest -n 4 tests/api'
        }
      }
    }
    
    stage('Run E2E Test') {
      steps {
        catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
            sh 'docker-compose up --build --abort-on-container-exit e2e-test'
            sh 'docker-compose run api-test pytest tests/e2e'
        }
      }
    }
  }

  post {
    always {
        sh "docker run --rm -v \$(pwd):/app -w /app alpine sh -c 'chmod -R 777 allure-results'"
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

      archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**',
                       fingerprint: true,
                       allowEmptyArchive: true
      
      // 실행이 끝난 후 컨테이너들 정리
      sh 'docker-compose down'
    }
  }
}