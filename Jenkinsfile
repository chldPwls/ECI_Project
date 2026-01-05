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

    stage('Install & Setup Docker') {
      steps {
        sh '''
          set -e
          
          # 1. Docker 소켓 확인 (가장 중요)
          if [ ! -S "/var/run/docker.sock" ]; then
            echo "ERROR: /var/run/docker.sock not found!"
            echo "Please ask admin to mount socket: -v /var/run/docker.sock:/var/run/docker.sock"
            exit 1
          fi

          # 2. Docker 명령어 확인 및 설치
          if ! command -v docker &> /dev/null; then
             echo "Docker command not found. Installing static binary..."
             mkdir -p $WORKSPACE/bin
             curl -fsSL https://download.docker.com/linux/static/stable/x86_64/docker-26.1.3.tgz -o docker.tgz
             tar xzvf docker.tgz --strip-components=1 -C $WORKSPACE/bin docker/docker
             chmod +x $WORKSPACE/bin/docker
             export PATH="$WORKSPACE/bin:$PATH"
             rm docker.tgz
          fi
          
          echo "Docker version:"
          docker --version
          
          # 3. Docker Compose 플러그인 확인 (없으면 설치)
          mkdir -p $HOME/.docker/cli-plugins/
          if [ ! -f "$HOME/.docker/cli-plugins/docker-compose" ]; then
              echo "Installing Docker Compose plugin..."
              curl -SL https://github.com/docker/compose/releases/download/v2.27.0/docker-compose-linux-x86_64 -o $HOME/.docker/cli-plugins/docker-compose
              chmod +x $HOME/.docker/cli-plugins/docker-compose
          fi
          
          docker compose version
        '''
      }
    }

    stage('API Test') {
      steps {
        catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
          withEnv(["PATH+DOCKER=${env.WORKSPACE}/bin"]) {
            sh '''
              export PATH="$WORKSPACE/bin:$PATH"
              docker compose down -v --remove-orphans
              rm -rf allure-results
              mkdir -p allure-results
              
              docker compose up --build --exit-code-from api-test api-test
            '''
          }
        }
      }
    }
    
    stage('E2E Test') {
      steps {
        withEnv(["PATH+DOCKER=${env.WORKSPACE}/bin"]) {
            sh '''
              export PATH="$WORKSPACE/bin:$PATH"
              # E2E Tests
              docker compose up --build --exit-code-from e2e-test e2e-test
            '''
        }
      }
    }
  }

  post {
    always {
      withEnv(["PATH+DOCKER=${env.WORKSPACE}/bin"]) {
          sh 'export PATH="$WORKSPACE/bin:$PATH" && docker compose down -v --remove-orphans || true'
      }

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
}
