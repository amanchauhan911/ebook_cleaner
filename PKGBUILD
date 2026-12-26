# Maintainer: Aman Chauhan <alpha7aman@gmail.com>
pkgname=ebook-cleaner
pkgver=0.1.0
pkgrel=1
pkgdesc="Strip injected ad links from PDF documents"
arch=('any')
url=""  # TODO: your repo URL once pushed
license=('MIT')
depends=('python' 'python-pymupdf')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("$pkgname-$pkgver.tar.gz")
sha256sums=('135b22cc863d9a321dc31b0c75bc8e3888a22b816861484f441b3c8c96243c7f')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
