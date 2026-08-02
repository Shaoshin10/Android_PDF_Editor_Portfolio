# Mobile PDF Editor — Portfolio Summary

**Mobile PDF Editor** is a functional Android-oriented prototype developed with Flutter and Dart.

The application implements a local document workflow:

- import PDF files through the system picker
- organise documents in a local folder structure
- display multi-page PDFs
- add drawings, text fields and handwritten signatures
- move and resize interactive editor elements
- attach comments to custom text regions
- export the result as a new local PDF file

<p align="center">
  <img src="docs/screenshots/04-editor-overview.jpg" alt="Mobile PDF Editor prototype" width="360">
</p>

## My contribution

I am responsible for the concept, architecture, Dart and Flutter implementation, mobile UI, local file handling, PDF processing, debugging and technical documentation.

## Engineering focus

The project covers more than a mobile interface. Its core engineering topics include:

- coordinate mapping between touch input, rendered pages and original PDF dimensions
- page-specific state management
- a shared model for different editor element types
- selection, movement and scaling of interactive overlays
- generation and reuse of transparent signature images
- asynchronous local file operations
- reconstruction of PDF files with additional content
- creation and recognition of PDF note annotations

Editor positions and sizes are stored as normalised values between `0.0` and `1.0`. This keeps placement independent from the current device resolution and allows coordinates to be mapped back to the original PDF page during export.

## Privacy-oriented prototype

The main workflow operates locally:

- no custom backend server
- no automatic cloud upload
- no account required for the core editing workflow
- stored signatures remain in the application's local document directory

This describes the prototype architecture and is not a claim of formal production security certification.

## Current limitations

The current export process renders the original pages and rebuilds the output PDF. Therefore, the original searchable text and vector layer may be lost. Added elements are flattened into the result and require a separate project format to remain fully editable after reopening.

Android storage integration, automated tests and support for additional Flutter platforms are planned improvements.

## Public repository scope

This repository is intentionally documentation-only. It does **not** contain:

- the runnable Flutter project
- production files from `lib/`
- Android build configuration
- editor and export implementation
- dependency lock files
- private development history

A small generalised Dart example is available in  
[code_samples/normalized_pdf_coordinates_example.dart](code_samples/normalized_pdf_coordinates_example.dart).

A guided walkthrough of the private source code can be offered during a hiring process.

## Author

**Justin Plath**

For the full project presentation, see the [German README](README.md).

## Rights

No open-source licence is granted. See [NOTICE.md](NOTICE.md).
