# Contributing to DataPulse AI

Thank you for your interest in contributing to DataPulse AI! This document provides guidelines and instructions for contributing.

## Getting Started

1. **Fork the repository** and clone your fork
2. **Create a feature branch** from `main`
3. **Follow the code style** guidelines below
4. **Write tests** for new features
5. **Create a pull request** with a clear description

## Development Setup

### Backend

```bash
cd backend
poetry install --with dev
poetry run pre-commit install
```

### Frontend

```bash
cd frontend
pnpm install
```

## Code Style

### Python

- **Type Hints**: All functions must have type hints
- **Format**: Use Black (configured in pyproject.toml)
- **Linting**: Use Ruff for linting
- **Imports**: Use isort for import organization
- **Naming**: Use snake_case for functions/variables, PascalCase for classes

```bash
# Format and lint
poetry run black .
poetry run ruff check . --fix
poetry run isort .
```

### TypeScript/React

- **Format**: Use Prettier
- **Linting**: Use ESLint
- **Naming**: Use camelCase for functions/variables, PascalCase for components
- **Styling**: Use Tailwind CSS utility classes

```bash
pnpm run format
pnpm run lint
```

## Testing

### Backend

```bash
# Run all tests
poetry run pytest

# Run with coverage
poetry run pytest --cov=app

# Run specific test file
poetry run pytest app/tests/test_auth.py

# Run specific test
poetry run pytest app/tests/test_auth.py::test_user_registration
```

### Frontend

```bash
# Run all tests
pnpm test

# Run in watch mode
pnpm test --watch

# Run with coverage
pnpm test --coverage
```

## Commit Messages

Follow the conventional commits format:

```
type(scope): subject

body (optional)

footer (optional)
```

### Types
- `feat`: A new feature
- `fix`: A bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

### Examples
- `feat(auth): implement JWT refresh token rotation`
- `fix(api): correct null reference in user endpoint`
- `docs: update installation instructions`

## Pull Request Process

1. **Update tests**: Ensure all tests pass and add new tests for new features
2. **Update documentation**: Update README, API docs, or other docs if needed
3. **Create PR with description**: Include what was changed and why
4. **Address review comments**: Respond to and resolve all feedback
5. **Rebase & merge**: Once approved, rebase onto main and merge

## Architecture Principles

### Backend

- **Separation of Concerns**: Keep API routes, business logic, and data access separate
- **Dependency Injection**: Use constructor injection for testability
- **Error Handling**: Always handle errors gracefully with appropriate logging
- **Async/Await**: Use async operations for I/O
- **Type Safety**: Full type hints throughout

### Frontend

- **Component Composition**: Small, reusable, single-responsibility components
- **State Management**: Use Zustand for global state, React hooks for local state
- **Error Boundaries**: Implement proper error handling
- **Accessibility**: Follow WAI-ARIA guidelines
- **Performance**: Use React.memo, useMemo, and useCallback appropriately

## Database Changes

For any database schema changes:

1. **Create migration**: `poetry run alembic revision --autogenerate -m "description"`
2. **Review migration**: Ensure it's correct and won't break existing data
3. **Test migration**: Run against test database first
4. **Document changes**: Update database documentation

## Performance Considerations

- **Database**: Use pagination, indexes, and query optimization
- **Caching**: Use Redis for frequently accessed data
- **API**: Return only necessary fields, use pagination
- **Frontend**: Code splitting, lazy loading, memoization
- **Tasks**: Use Celery for long-running operations

## Security

- **Never commit secrets**: Use environment variables
- **Input validation**: Always validate user input
- **SQL injection**: Use parameterized queries (SQLAlchemy handles this)
- **CORS**: Configure appropriately for your domain
- **Authentication**: Always protect sensitive endpoints
- **Rate limiting**: Implement rate limiting for public APIs

## Documentation

- **Docstrings**: Use clear, concise docstrings for functions/classes
- **Comments**: Only add comments for non-obvious logic
- **README**: Keep it up-to-date with setup and usage instructions
- **API Docs**: FastAPI auto-generates docs; ensure they're accurate

## Release Process

1. Update version numbers in:
   - `backend/pyproject.toml`
   - `frontend/package.json`
2. Update CHANGELOG
3. Tag release: `git tag v1.0.0`
4. Push tags: `git push origin --tags`

## Questions or Issues?

- Check existing issues and discussions
- Create a new issue with clear description
- Ask in PR comments
- Reach out to maintainers

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Help fellow contributors
- Report issues through appropriate channels

Thank you for contributing! 🚀
