#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using U = std::uint64_t;
constexpr int N = 64;
std::array<U, N> adj{};
std::vector<U> edges;

long long m2_removed(U removed, int k) {
    std::vector<int> vertices;
    U pending = removed;
    while (pending) {
        U bit = pending & -pending; pending -= bit;
        vertices.push_back(__builtin_ctzll(bit));
    }
    long long degree_sum = 0, degree_pairs = 0, distance_two_pairs = 0;
    for (int v : vertices) {
        int d = __builtin_popcountll(adj[v] & removed);
        degree_sum += d;
        degree_pairs += 1LL * d * (d - 1) / 2;
    }
    for (std::size_t i = 0; i < vertices.size(); ++i)
        for (std::size_t j = i + 1; j < vertices.size(); ++j)
            if (__builtin_popcount(static_cast<unsigned>(vertices[i] ^ vertices[j])) == 2)
                ++distance_two_pairs;
    const long long internal_edges = degree_sum / 2;
    const long long m = 192 - 6LL * k + internal_edges;
    const long long q = 960 - 45LL * k + 10LL * internal_edges
                      + 2LL * distance_two_pairs - degree_pairs;
    return m * (m - 1) / 2 - q;
}

long long m3(U mask) {
    int d[N] = {}, degree_sum = 0;
    U pending = mask;
    while (pending) {
        U bit = pending & -pending; pending -= bit;
        int v = __builtin_ctzll(bit);
        d[v] = __builtin_popcountll(adj[v] & mask); degree_sum += d[v];
    }
    long long m = degree_sum / 2;
    if (m < 3) return 0;
    long long q = 0, wedges = 0, triangles = 0;
    for (int v = 0; v < N; ++v) {
        if (!(mask & (U{1} << v))) continue;
        long long dv = d[v];
        q += dv * (dv - 1) / 2;
        triangles += dv * (dv - 1) * (dv - 2) / 6;
        U ns = adj[v] & mask;
        while (ns) {
            U bit = ns & -ns; ns -= bit;
            int w = __builtin_ctzll(bit);
            if (v < w) {
                long long z = d[v] + d[w] - 2;
                wedges += z * (z - 1) / 2;
            }
        }
    }
    return m * (m - 1) * (m - 2) / 6 - q * (m - 2) + wedges - triangles;
}

long long m4_complement_of_triple(U triple) {
    long long sum = 0;
    const U all = ~U{0};
    for (std::size_t i = 0; i < edges.size(); ++i) {
        U a = edges[i];
        if (a & triple) continue;
        for (std::size_t j = i + 1; j < edges.size(); ++j) {
            U b = edges[j];
            if ((b & triple) || (a & b)) continue;
            sum += m2_removed(triple | a | b, 7);
        }
    }
    if (sum % 6) std::abort();
    return sum / 6;
}

long long triple_plus_four_matchings() {
    std::vector<U> triples;
    for (int a = 0; a < N; ++a)
        for (int b = a + 1; b < N; ++b)
            for (int c = b + 1; c < N; ++c) {
                const int e = ((adj[a] >> b) & 1)
                            + ((adj[a] >> c) & 1)
                            + ((adj[b] >> c) & 1);
                if (e == 2) triples.push_back((U{1} << a) | (U{1} << b) | (U{1} << c));
            }
    long long total = 0;
    for (U triple : triples) total += m4_complement_of_triple(triple);
    return total;
}

long long six_by_four_matchings() {
    long long sum = 0, four_matching_count = 0;
    const int n = static_cast<int>(edges.size());
    for (int i = 0; i < n; ++i) {
        U a = edges[i];
        for (int j = i + 1; j < n; ++j) {
            U ab = a | edges[j];
            if (a & edges[j]) continue;
            for (int k = j + 1; k < n; ++k) {
                U abc = ab | edges[k];
                if (ab & edges[k]) continue;
                for (int l = k + 1; l < n; ++l) {
                    U used = abc | edges[l];
                    if (abc & edges[l]) continue;
                    ++four_matching_count;
                    sum += m2_removed(used, 8);
                }
            }
        }
    }
    if (four_matching_count != 39'408'480 || sum % 15) std::abort();
    return sum / 15;
}

long long six_by_triples() {
    U all = ~U{0}; long long sum = 0;
    for (std::size_t i = 0; i < edges.size(); ++i)
        for (std::size_t j = i + 1; j < edges.size(); ++j) {
            U a = edges[i], b = edges[j];
            if (a & b) continue;
            for (std::size_t k = j + 1; k < edges.size(); ++k) {
                U c = edges[k];
                if (!(c & (a | b))) sum += m3(all & ~(a | b | c));
            }
        }
    if (sum % 20) std::abort();
    return sum / 20;
}

int main() {
    for (int v = 0; v < N; ++v)
        for (int axis = 0; axis < 6; ++axis)
            adj[v] |= U{1} << (v ^ (1 << axis));
    for (int v = 0; v < N; ++v)
        for (int axis = 0; axis < 6; ++axis) {
            int w = v ^ (1 << axis);
            if (v < w) edges.push_back((U{1} << v) | (U{1} << w));
        }
    long long a = six_by_four_matchings(), b = six_by_triples();
    if (a != b) return 2;
    const long long triple_plus_four = triple_plus_four_matchings();
    std::cout << "pair_recursion=" << a << "\ntriple_recursion=" << b
              << "\ntriple_plus_four=" << triple_plus_four << "\n";
}
