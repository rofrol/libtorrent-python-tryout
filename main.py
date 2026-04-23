import libtorrent as lt
import time

ses = lt.session()
ses.listen_on(6881, 6891)
ses.set_settings(
    {"choking_algorithm": lt.settings_pack.fixed_slots_choker, "unchoke_slots_limit": 0}
)

magnet = "magnet:?xt=urn:btih:717FDE0F728DE6CEA5B058A644B259632488B7EE&dn=Mr. Inbetween (2018) Season 1-3 S01-S03 + Specials (1080p AMZN WEB-DL x265 HEVC 10bit EAC3 5.1 Ghost) [QxR]&tr=udp://tracker.opentrackr.org:1337/announce&tr=udp://tracker.torrent.eu.org:451/announce&tr=udp://p4p.arenabg.ch:1337/announce&tr=udp://tracker.openbittorrent.com:6969/announce&tr=udp://tracker.zer0day.to:1337/announce&tr=udp://tracker.leechers-paradise.org:6969/announce&tr=udp://coppersurfer.tk:6969/announce"

atp = lt.parse_magnet_uri(magnet)
atp.save_path = "./downloads"
# https://github.com/qbittorrent/qBittorrent/issues/22429#issuecomment-3531287718

# if (limit < 10 && limit > 0) limit = 10;
# https://github.com/arvidn/libtorrent/blob/82808a29208e4c415a5b858d8b251ebec92f7bee/src/peer_class.cpp#L43
# 0 means infinite
# https://github.com/arvidn/libtorrent/blob/82808a29208e4c415a5b858d8b251ebec92f7bee/include/libtorrent/aux_/bandwidth_limit.hpp#L53
atp.upload_limit = 0

h = ses.add_torrent(atp)

print("Adding magnet...")

while not h.has_metadata():
    print("Waiting for metadata...")
    time.sleep(1)

print("Metadata received!")

while h.status().state != lt.torrent_status.seeding:
    s = h.status()
    print(
        f"{s.progress * 100:.2f}% ↓ {s.download_rate / 1000:.1f} kB/s ↑ {s.upload_rate / 1000:.1f} kB/s peers: {s.num_peers}"
    )
    time.sleep(1)

print("Download complete!")
