# Defense-in-Depth Validation

## Overview

When you fix a bug caused by invalid data, adding validation at one place feels sufficient. But that single check can be bypassed by different code paths, refactoring, or mocks.

**Core principle:** Once the root-cause fix is verified, add validation at the layers the bad data passed through where a repeat would be costly (data loss, writes outside the intended directory). Propose these layers as a follow-up to the fix, not as part of it.

## Why Multiple Layers

The fix at the source closes the path this bug took. Extra layers cover other paths to the same bad state:
- Entry validation catches most bad input
- Business logic checks catch input that is valid in general but wrong for this operation
- Environment guards prevent context-specific dangers
- Debug logging helps when the other layers fail

Each layer is more code to maintain, so add one only where a repeat would be costly and you can name how the existing checks could be bypassed.

## The Four Layers

### Layer 1: Entry Point Validation
**Purpose:** Reject obviously invalid input at API boundary

```typescript
function createProject(name: string, workingDirectory: string) {
  if (!workingDirectory || workingDirectory.trim() === '') {
    throw new Error('workingDirectory cannot be empty');
  }
  if (!existsSync(workingDirectory)) {
    throw new Error(`workingDirectory does not exist: ${workingDirectory}`);
  }
  if (!statSync(workingDirectory).isDirectory()) {
    throw new Error(`workingDirectory is not a directory: ${workingDirectory}`);
  }
  // ... proceed
}
```

### Layer 2: Business Logic Validation
**Purpose:** Ensure data makes sense for this operation

```typescript
function initializeWorkspace(projectDir: string, sessionId: string) {
  if (!projectDir) {
    throw new Error('projectDir required for workspace initialization');
  }
  // ... proceed
}
```

### Layer 3: Environment Guards
**Purpose:** Prevent dangerous operations in specific contexts

```typescript
async function gitInit(directory: string) {
  // In tests, refuse git init outside temp directories
  if (process.env.NODE_ENV === 'test') {
    const normalized = normalize(resolve(directory));
    const tmpDir = normalize(resolve(tmpdir()));

    if (!normalized.startsWith(tmpDir)) {
      throw new Error(
        `Refusing git init outside temp dir during tests: ${directory}`
      );
    }
  }
  // ... proceed
}
```

### Layer 4: Debug Instrumentation
**Purpose:** Capture context for forensics

```typescript
async function gitInit(directory: string) {
  const stack = new Error().stack;
  logger.debug('About to git init', {
    directory,
    cwd: process.cwd(),
    stack,
  });
  // ... proceed
}
```

## Applying the Pattern

After the root-cause fix is verified:

1. **Trace the data flow** - Where does bad value originate? Where used?
2. **Map the checkpoints** - List the points the data passes through
3. **Choose the layers worth adding** - Those where a repeat would be costly and a bypass can be named
4. **Propose them as a follow-up** - Separate from the fix, for your human partner to accept or decline
5. **Test each added layer** - Try to bypass layer 1, verify layer 2 catches it

## Example

Bug: Empty `projectDir` caused `git init` in source code

**Data flow:**
1. Test setup → empty string
2. `Project.create(name, '')`
3. `WorkspaceManager.createWorkspace('')`
4. `git init` runs in `process.cwd()`

A repeat here is costly (a stray `git init` writes into the source tree), so layers were worth adding.

**Four layers, each with a bypass that can be named:**
- Layer 1: `Project.create()` validates not empty/exists/writable. Other code paths skip this entry point.
- Layer 2: `WorkspaceManager` validates projectDir not empty. Mocks skip this check.
- Layer 3: `WorktreeManager` refuses git init outside tmpdir in tests. Covers platform edge cases the first two miss.
- Layer 4: Stack trace logging before git init. Identifies the caller when the other layers are bypassed.

## Key Insight

A single validation point can be bypassed. Add the layers whose bypass you can name, and leave out the ones you can't.
