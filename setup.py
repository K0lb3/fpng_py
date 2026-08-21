from setuptools import setup, find_packages, Extension
import platform

with open("README.md", "r") as fh:
    long_description = fh.read()

extra_compile_args = [
    "-DPy_LIMITED_API=0x03060000",
    "-fPIC",
    "-fno-strict-aliasing",
    "-D_LARGEFILE64_SOURCE=1",
    "-D_FILE_OFFSET_BITS=64",
    "-Isrc",
]

extra_compile_args_sse = [
    *extra_compile_args,
    "-DFPNG_NO_SSE=0",
    "-msse4.1",
    "-mpclmul",
]

extra_compile_args_no_sse = [
    *extra_compile_args,
    "-DFPNG_NO_SSE=1",
]

arch = platform.machine().lower()
is_x86 = arch in {"x86_64", "amd64", "i386", "i686"}

extension = Extension(
    "fpng_py._fpng_py",
    [
        "fpng_py/fpng_py.cpp",
        "fpng/src/fpng.cpp",
    ],
    language="c++",
    include_dirs=["fpng/src"],
    # Select flags deterministically by architecture.
    extra_compile_args=extra_compile_args_sse if is_x86 else extra_compile_args_no_sse,
)

setup(
    name="fpng_py",
    description="",
    author="K0lb3",
    version="0.0.3",
    keywords=["png", "compression"],
    classifiers=[
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Developers",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3",
        "Topic :: Multimedia :: Graphics",
    ],
    url="https://github.com/K0lb3/fpng_py",
    download_url="https://github.com/K0lb3/fpng_py/tarball/master",
    packages=find_packages(),
    long_description=long_description,
    long_description_content_type="text/markdown",
    install_requires=[],
    ext_modules=[extension],
)
