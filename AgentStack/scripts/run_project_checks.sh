#!/usr/bin/env bash

set -euo pipefail

find_first_dir() {
  local dir_name="$1"
  find . -maxdepth 3 -type d -name "$dir_name" -print -quit | sed 's#^\./##'
}

has_file() {
  local pattern="$1"
  find . -maxdepth 3 -name "$pattern" -print -quit | grep -q .
}

run_python_checks() {
  local source_dir test_dir python_bin

  source_dir="$(find_first_dir src || true)"
  test_dir="$(find_first_dir tests || true)"

  if [[ -z "$source_dir" && -d backend/app ]]; then
    source_dir="backend/app"
  fi
  if [[ -z "$test_dir" && -d backend/tests ]]; then
    test_dir="backend/tests"
  fi

  python_bin="python3"
  if [[ -x ".venv/bin/python" ]]; then
    python_bin=".venv/bin/python"
  fi

  if [[ -n "$source_dir" ]]; then
    echo "Running Python syntax check on $source_dir"
    "$python_bin" -m compileall "$source_dir"
  fi

  if [[ -n "$test_dir" ]]; then
    if "$python_bin" -m pytest --version >/dev/null 2>&1; then
      echo "Running pytest on $test_dir"
      "$python_bin" -m pytest "$test_dir"
    else
      echo "pytest is not available; skipped test execution."
    fi
  else
    echo "No Python test directory detected; skipped test execution."
  fi
}

run_java_checks() {
  if [[ -x "./mvnw" ]] || has_file "pom.xml"; then
    echo "Running Maven verify"
    if [[ -x "./mvnw" ]]; then
      ./mvnw -B verify
    else
      mvn -B verify
    fi
    return
  fi

  if [[ -x "./gradlew" ]] || has_file "build.gradle" || has_file "build.gradle.kts"; then
    echo "Running Gradle check"
    if [[ -x "./gradlew" ]]; then
      ./gradlew check
    else
      gradle check
    fi
    return
  fi

  echo "Java project detected but no Maven/Gradle entrypoint found." >&2
  return 1
}

has_python=false
has_java=false

if has_file "requirements.txt" || has_file "requirements-*.txt" || has_file "pyproject.toml" || has_file "setup.py"; then
  has_python=true
fi

if has_file "pom.xml" || has_file "build.gradle" || has_file "build.gradle.kts" || has_file "settings.gradle" || has_file "settings.gradle.kts" || has_file "mvnw" || has_file "gradlew"; then
  has_java=true
fi

if [[ "$has_python" == true ]]; then
  run_python_checks
fi

if [[ "$has_java" == true ]]; then
  run_java_checks
fi

if [[ "$has_python" != true && "$has_java" != true ]]; then
  echo "No supported Python or Java project files were detected." >&2
  exit 1
fi
