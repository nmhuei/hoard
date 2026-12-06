#include "p1groxy/content_coding.hpp"

#include <cctype>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

static std::vector<std::uint8_t> read_file(const std::string& path) {
    std::ifstream f(path, std::ios::binary);
    return std::vector<std::uint8_t>(std::istreambuf_iterator<char>(f), {});
}

static std::string printable(const std::vector<std::uint8_t>& data) {
    std::string out;
    for (auto c : data) {
        if (std::isprint(c) || c == '\n' || c == '\r' || c == '\t') {
            out.push_back(static_cast<char>(c));
        } else {
            out.push_back('.');
        }
    }
    return out;
}

static void dump(const std::string& label, const std::vector<std::uint8_t>& data) {
    std::cout << "== " << label << " size=" << data.size() << "\n";
    auto text = printable(data);
    if (text.size() > 1200) {
        text.resize(1200);
        text += "...";
    }
    std::cout << text << "\n";
}

int main(int argc, char** argv) {
    if (argc < 2) {
        std::cerr << "usage: zlib_fragment_probe chunk.bin...\n";
        return 2;
    }

    p1groxy::ContentCoding coding;
    std::vector<std::uint8_t> joined;
    for (int i = 1; i < argc; i++) {
        auto bytes = read_file(argv[i]);
        joined.insert(joined.end(), bytes.begin(), bytes.end());
    }
    try {
        auto full = coding.decode("deflate", joined);
        dump("full-stream", full);
    } catch (const std::exception& e) {
        std::cout << "== full-stream error=" << e.what() << "\n";
    }

    p1groxy::ContentCoding fresh_each;
    for (int i = 1; i < argc; i++) {
        auto bytes = read_file(argv[i]);
        try {
            p1groxy::ContentCoding fresh;
            auto out = fresh.decode_transfer_fragment("deflate", bytes);
            dump(std::string("fragment-fresh-") + std::to_string(i), out);
        } catch (const std::exception& e) {
            std::cout << "== fragment-fresh-" << i << " error=" << e.what() << "\n";
        }
        try {
            auto out = fresh_each.decode_transfer_fragment("deflate", bytes);
            dump(std::string("fragment-shared-") + std::to_string(i), out);
        } catch (const std::exception& e) {
            std::cout << "== fragment-shared-" << i << " error=" << e.what() << "\n";
        }
    }
    return 0;
}
