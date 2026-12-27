#pragma once

#include <cstdint>
#include <string>

class CassetteGate {
 public:
  void seat(bool closed) {
    seated_ = closed;
    if (!closed) {
      selected_.clear();
      conflict_ = false;
      reset_reads();
    }
  }

  void tag(const std::string &uid) {
    if (uid == candidate_) return;
    if (!selected_.empty() && uid != selected_) conflict_ = true;
    candidate_ = uid;
    reset_reads();
  }

  void scan(bool matched, uint32_t now) {
    expire(now);
    if (!matched) {
      consecutive_ = 0;
      return;
    }
    if (!seated_ || conflict_ || candidate_.empty()) return;
    last_read_ = now;
    // The first result may belong to a poll already in flight at seating.
    if (consecutive_ < 2) ++consecutive_;
    if (consecutive_ == 2) {
      selected_ = candidate_;
      ready_ = true;
    }
  }

  void expire(uint32_t now) {
    if (now - last_read_ >= 750) reset_reads();
  }

  bool ready() const { return ready_; }
  std::string uid() const { return ready_ ? selected_ : ""; }

 private:
  void reset_reads() {
    consecutive_ = 0;
    ready_ = false;
  }

  std::string candidate_, selected_;
  uint32_t last_read_{0};
  uint8_t consecutive_{0};
  bool seated_{false}, ready_{false}, conflict_{false};
};

// ESPHome emits its globals before including user headers.
inline CassetteGate cassette_gate;
