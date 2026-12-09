node {
    stage('Checkout  script') {
        git branch: 'main',
            url: 'https://github.com/yuvalklechvsky44/aviram-homework.git'
    }

    stage('Create the build job') {
        jobDsl targets: 'jobs.groovy'
    }
}