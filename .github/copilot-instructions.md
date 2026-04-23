# Workflow

The environment variable `DEPS_IMAGE` contains the Docker image with all dependencies pre-installed.
**All project code and tests MUST run inside this container:**

```bash
docker run --rm -v "$(pwd):/repo" -w /repo "$DEPS_IMAGE" python3 -m pytest tests/middleware/test_shared_data.py::test_shared_data_middleware tests/test_debug.py::TestDebugHelpers::test_debug_help tests/test_exceptions.py::test_response_header_content_type_should_contain_charset tests/test_test.py::test_content_type tests/test_wrappers.py::TestSetCookie::test_httponly tests/test_wrappers.py::TestSetCookie::test_samesite tests/test_wrappers.py::TestSetCookie::test_secure tests/test_wrappers.py::TestSetCookie::test_secure_and_httponly tests/test_wrappers.py::test_base_response tests/test_wrappers.py::test_common_response_descriptors -xvs
```

Do NOT `pip install` on the host — the container already has everything.
Make sure all tests passed after making changes.
