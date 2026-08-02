/// Generalisierter Portfolio-Auszug.
/// Die Produktionsimplementierung und PDF-Bibliotheksaufrufe sind nicht enthalten.

class PageSize {
  const PageSize({
    required this.width,
    required this.height,
  })  : assert(width > 0),
        assert(height > 0);

  final double width;
  final double height;
}

class PagePoint {
  const PagePoint({
    required this.x,
    required this.y,
  });

  final double x;
  final double y;
}

class NormalizedPagePoint {
  const NormalizedPagePoint({
    required this.x,
    required this.y,
  });

  final double x;
  final double y;
}

class PdfCoordinateMapper {
  const PdfCoordinateMapper();

  NormalizedPagePoint normalize({
    required PagePoint pointOnRenderedPage,
    required PageSize renderedPageSize,
  }) {
    _validateSize(renderedPageSize);

    return NormalizedPagePoint(
      x: _clampUnit(pointOnRenderedPage.x / renderedPageSize.width),
      y: _clampUnit(pointOnRenderedPage.y / renderedPageSize.height),
    );
  }

  PagePoint denormalize({
    required NormalizedPagePoint normalizedPoint,
    required PageSize targetPageSize,
  }) {
    _validateSize(targetPageSize);

    return PagePoint(
      x: _clampUnit(normalizedPoint.x) * targetPageSize.width,
      y: _clampUnit(normalizedPoint.y) * targetPageSize.height,
    );
  }

  double _clampUnit(double value) {
    if (!value.isFinite) {
      throw const FormatException('Coordinate must be finite.');
    }

    return value.clamp(0.0, 1.0).toDouble();
  }

  void _validateSize(PageSize size) {
    if (!size.width.isFinite || !size.height.isFinite) {
      throw const FormatException('Page size must be finite.');
    }

    if (size.width <= 0 || size.height <= 0) {
      throw const FormatException('Page size must be positive.');
    }
  }
}
