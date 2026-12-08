from molad.helper import MoladHelper
from molad.helper import MoladDetails
from molad.helper import Molad
from molad.helper import RoshChodesh
from zoneinfo import ZoneInfo
import datetime
import pytest

molads = [
    (
        'Regular Year',
        datetime.datetime(2023, 2, 15),
        MoladDetails(
            molad=Molad(
                friendly="Monday, 12:40 pm and 11 chalakim",
                day="Monday",
                hours=12,
                minutes=40,
                chalakim=11,
                am_or_pm="pm",
                timestamp=datetime.datetime(2023, 2, 20, 10, 19, 40, 170667, tzinfo=datetime.timezone.utc),
            ),
            is_shabbos_mevorchim=False,
            is_upcoming_shabbos_mevorchim=True,
            rosh_chodesh=RoshChodesh(
                month="Adar",
                days=["Tuesday", "Wednesday"],
                gdays=[datetime.date(2023, 2, 21), datetime.date(2023, 2, 22)],
                text="Tuesday & Wednesday",
            )
        )
    ),
    (
        'Leap Year Before Adar',
        datetime.datetime(2023, 11, 11),
        MoladDetails(
            molad=Molad(
                friendly="Monday, 7:17 am and 2 chalakim",
                day="Monday",
                hours=7,
                minutes=17,
                chalakim=2,
                am_or_pm="am",
                timestamp=datetime.datetime(2023, 11, 13, 4, 56, 10, 170667, tzinfo=datetime.timezone.utc),
            ),
            is_shabbos_mevorchim=True,
            is_upcoming_shabbos_mevorchim=True,
            rosh_chodesh=RoshChodesh(
                month="Kislev",
                days=["Tuesday"],
                gdays=[datetime.date(2023, 11, 14)],
                text="Tuesday",
            )
        )
    ),
    (
        'Leap Year After Adar',
        datetime.datetime(2024, 5, 6),
        MoladDetails(
            molad=Molad(
                friendly="Wednesday, 11:41 am and 8 chalakim",
                day="Wednesday",
                hours=11,
                minutes=41,
                chalakim=8,
                am_or_pm="am",
                timestamp=datetime.datetime(2024, 5, 8, 9, 20, 30, 170667, tzinfo=datetime.timezone.utc),
            ),
            is_shabbos_mevorchim=False,
            is_upcoming_shabbos_mevorchim=False,
            rosh_chodesh=RoshChodesh(
                month="Iyar",
                days=["Wednesday", "Thursday"],
                gdays=[datetime.date(2024, 5, 8), datetime.date(2024, 5, 9)],
                text="Wednesday & Thursday",
            )
        )
    ),
    (
        'Leap Year During Shevat',
        datetime.datetime(2024, 2, 2),
        MoladDetails(
            molad=Molad(
                friendly="Friday, 9:29 pm and 5 chalakim",
                day="Friday",
                hours=9,
                minutes=29,
                chalakim=5,
                am_or_pm="pm",
                timestamp=datetime.datetime(2024, 2, 9, 19, 8, 20, 170667, tzinfo=datetime.timezone.utc),
            ),
            is_shabbos_mevorchim=False,
            is_upcoming_shabbos_mevorchim=True,
            rosh_chodesh=RoshChodesh(
                month="Adar I",
                days=["Friday", "Shabbos"],
                gdays=[datetime.date(2024, 2, 9), datetime.date(2024, 2, 10)],
                text="Friday & Shabbos",
            )
        )
    ),
    (
        'Leap Year During Adar 1',
        datetime.datetime(2024, 3, 4),
        MoladDetails(
            molad=Molad(
                friendly="Sunday, 10:13 am and 6 chalakim",
                day="Sunday",
                hours=10,
                minutes=13,
                chalakim=6,
                am_or_pm="am",
                timestamp=datetime.datetime(2024, 3, 10, 7, 52, 23, 504000, tzinfo=datetime.timezone.utc),
            ),
            is_shabbos_mevorchim=False,
            is_upcoming_shabbos_mevorchim=True,
            rosh_chodesh=RoshChodesh(
                month="Adar II",
                days=["Sunday", "Monday"],
                gdays=[datetime.date(2024, 3, 10), datetime.date(2024, 3, 11)],
                text="Sunday & Monday",
            )
        )
    ),
    (
        'Leap Year During Adar 2',
        datetime.datetime(2024, 4, 4),
        MoladDetails(
            molad=Molad(
                friendly="Monday, 10:57 pm and 7 chalakim",
                day="Monday",
                hours=10,
                minutes=57,
                chalakim=7,
                am_or_pm="pm",
                timestamp=datetime.datetime(2024, 4, 8, 20, 36, 26, 837333, tzinfo=datetime.timezone.utc),
            ),
            is_shabbos_mevorchim=False,
            is_upcoming_shabbos_mevorchim=True,
            rosh_chodesh=RoshChodesh(
                month="Nissan",
                days=["Tuesday"],
                gdays=[datetime.date(2024, 4, 9)],
                text="Tuesday",
            )
        )
    ),
    (
        'Far Past Year',
        datetime.datetime(1823, 3, 7),
        MoladDetails(
            molad=Molad(
                friendly="Wednesday, 8:51 am and 4 chalakim",
                day="Wednesday",
                hours=8,
                minutes=51,
                chalakim=4,
                am_or_pm="am",
                timestamp=datetime.datetime(1823, 3, 12, 6, 30, 16, 837333, tzinfo=datetime.timezone.utc),
            ),
            is_shabbos_mevorchim=False,
            is_upcoming_shabbos_mevorchim=True,
            rosh_chodesh=RoshChodesh(
                month="Nissan",
                days=["Thursday"],
                gdays=[datetime.date(1823, 3, 13)],
                text="Thursday",
            )
        )
    ),
    (
        'Far Future Year',
        datetime.datetime(2122, 12, 26),
        MoladDetails(
            molad=Molad(
                friendly="Monday, 7:29 pm and 4 chalakim",
                day="Monday",
                hours=7,
                minutes=29,
                chalakim=4,
                am_or_pm="pm",
                timestamp=datetime.datetime(2122, 12, 28, 17, 8, 16, 837333, tzinfo=datetime.timezone.utc),
            ),
            is_shabbos_mevorchim=True,
            is_upcoming_shabbos_mevorchim=True,
            rosh_chodesh=RoshChodesh(
                month="Tevet",
                days=["Tuesday", "Wednesday"],
                gdays=[datetime.date(2122, 12, 29), datetime.date(2122, 12, 30)],
                text="Tuesday & Wednesday",
            )
        )
    ),
    (
    'Two Day Rosh Chodesh Friday and Shabbos - Shabbos Mevorchim - Friday Before Sunset',
        datetime.datetime(2023, 4, 14, 11),
        MoladDetails(
            molad=Molad(
                friendly="Thursday, 2:08 pm and 13 chalakim",
                day="Thursday",
                hours=2,
                minutes=8,
                chalakim=13,
                am_or_pm="pm",
                timestamp=datetime.datetime(2023, 4, 20, 11, 47, 46, 837333, tzinfo=datetime.timezone.utc),
            ),
            is_shabbos_mevorchim=False,
            is_upcoming_shabbos_mevorchim=True,
            rosh_chodesh=RoshChodesh(
                month="Iyar",
                days=["Friday", "Shabbos"],
                gdays=[datetime.date(2023, 4, 21), datetime.date(2023, 4, 22)],
                text="Friday & Shabbos",
            )
        )
    ),
    (
    'Two Day Rosh Chodesh Friday and Shabbos - Shabbos Mevorchim - Friday After Sunset',
        datetime.datetime(2023, 4, 14, 23),
        MoladDetails(
            molad=Molad(
                friendly="Thursday, 2:08 pm and 13 chalakim",
                day="Thursday",
                hours=2,
                minutes=8,
                chalakim=13,
                am_or_pm="pm",
                timestamp=datetime.datetime(2023, 4, 20, 11, 47, 46, 837333, tzinfo=datetime.timezone.utc),
            ),
            is_shabbos_mevorchim=True,
            is_upcoming_shabbos_mevorchim=True,
            rosh_chodesh=RoshChodesh(
                month="Iyar",
                days=["Friday", "Shabbos"],
                gdays=[datetime.date(2023, 4, 21), datetime.date(2023, 4, 22)],
                text="Friday & Shabbos",
            )
        )
    ),
    (
    'Two Day Rosh Chodesh Friday and Shabbos - Friday Before Sunset',
        datetime.datetime(2023, 4, 21, 11),
        MoladDetails(
            molad=Molad(
                friendly="Thursday, 2:08 pm and 13 chalakim",
                day="Thursday",
                hours=2,
                minutes=8,
                chalakim=13,
                am_or_pm="pm",
                timestamp=datetime.datetime(2023, 4, 20, 11, 47, 46, 837333, tzinfo=datetime.timezone.utc),
            ),
            is_shabbos_mevorchim=False,
            is_upcoming_shabbos_mevorchim=False,
            rosh_chodesh=RoshChodesh(
                month="Iyar",
                days=["Friday", "Shabbos"],
                gdays=[datetime.date(2023, 4, 21), datetime.date(2023, 4, 22)],
                text="Friday & Shabbos",
            )
        )
    ),
    (
    'Two Day Rosh Chodesh Friday and Shabbos - Friday After Sunset',
        datetime.datetime(2023, 4, 21, 23),
        MoladDetails(
            molad=Molad(
                friendly="Thursday, 2:08 pm and 13 chalakim",
                day="Thursday",
                hours=2,
                minutes=8,
                chalakim=13,
                am_or_pm="pm",
                timestamp=datetime.datetime(2023, 4, 20, 11, 47, 46, 837333, tzinfo=datetime.timezone.utc),
            ),
            is_shabbos_mevorchim=False,
            is_upcoming_shabbos_mevorchim=False,
            rosh_chodesh=RoshChodesh(
                month="Iyar",
                days=["Friday", "Shabbos"],
                gdays=[datetime.date(2023, 4, 21), datetime.date(2023, 4, 22)],
                text="Friday & Shabbos",
            )
        )
    ),
    (
        'Shabbos Leading into Yom Tov',
        datetime.datetime(2025, 4, 6),
        MoladDetails(
            molad=Molad(
                friendly="Sunday, 8:30 pm and 2 chalakim",
                day="Sunday",
                hours=8,
                minutes=30,
                chalakim=2,
                am_or_pm="pm",
                timestamp=datetime.datetime(2025, 4, 27, 18, 9, 10, 170667, tzinfo=datetime.timezone.utc),
            ),
            is_shabbos_mevorchim=False,
            is_upcoming_shabbos_mevorchim=False,
            rosh_chodesh=RoshChodesh(
                month="Iyar",
                days=["Monday", "Tuesday"],
                gdays=[datetime.date(2025, 4, 28), datetime.date(2025, 4, 29)],
                text="Monday & Tuesday",
            )
        )
    ),
]

@pytest.mark.parametrize('name,date,expected', molads)
def test_molad(name, date, expected):
    calculated = get_molad(date)

    assert calculated.molad.friendly == expected.molad.friendly
    assert calculated.molad.day == expected.molad.day
    assert calculated.molad.hours == expected.molad.hours
    assert calculated.molad.minutes == expected.molad.minutes
    assert calculated.molad.chalakim == expected.molad.chalakim
    assert calculated.molad.am_or_pm == expected.molad.am_or_pm
    assert calculated.molad.timestamp == expected.molad.timestamp
    assert calculated.molad.timestamp.tzinfo == ZoneInfo('Asia/Jerusalem')
    assert calculated.is_shabbos_mevorchim == expected.is_shabbos_mevorchim
    assert calculated.is_upcoming_shabbos_mevorchim == expected.is_upcoming_shabbos_mevorchim
    assert calculated.rosh_chodesh.month == expected.rosh_chodesh.month
    assert calculated.rosh_chodesh.days == expected.rosh_chodesh.days
    assert calculated.rosh_chodesh.gdays == expected.rosh_chodesh.gdays
    assert calculated.rosh_chodesh.text == expected.rosh_chodesh.text


class Config:
    def __init__(self, time_zone='Asia/Jerusalem'):
        self.latitude = 0
        self.longitude = 0
        self.time_zone = time_zone


def get_molad(d, time_zone='Asia/Jerusalem') -> MoladDetails:
    config = Config(time_zone=time_zone)
    mh = MoladHelper(config)
    return mh.get_molad(d)


def test_molad_timestamp_timezones():
    # Winter in Jerusalem (+02:00) vs New York (-05:00) vs UTC
    winter_date = datetime.datetime(2023, 2, 15)
    expected_winter_utc = datetime.datetime(2023, 2, 20, 10, 19, 40, 170667, tzinfo=datetime.timezone.utc)
    for tz_name, expected_offset in [
        ('Asia/Jerusalem', datetime.timedelta(hours=2)),
        ('America/New_York', datetime.timedelta(hours=-5)),
        ('UTC', datetime.timedelta(0)),
    ]:
        ts = get_molad(winter_date, time_zone=tz_name).molad.timestamp
        assert ts == expected_winter_utc
        assert ts.utcoffset() == expected_offset

    # Summer in Jerusalem (+03:00) vs New York (-04:00)
    summer_date = datetime.datetime(2024, 5, 6)
    expected_summer_utc = datetime.datetime(2024, 5, 8, 9, 20, 30, 170667, tzinfo=datetime.timezone.utc)
    for tz_name, expected_offset in [
        ('Asia/Jerusalem', datetime.timedelta(hours=3)),
        ('America/New_York', datetime.timedelta(hours=-4)),
        ('UTC', datetime.timedelta(0)),
    ]:
        ts = get_molad(summer_date, time_zone=tz_name).molad.timestamp
        assert ts == expected_summer_utc
        assert ts.utcoffset() == expected_offset


def test_molad_year_mod_19_zero_and_27th_of_month():
    # 5776 is year % 19 == 0 (Tishrei 5776 molad: Sunday, 5:07 pm and 9 chalakim)
    mh = MoladHelper(Config(time_zone='Asia/Jerusalem'))
    tishrei_5776 = mh.get_actual_molad(datetime.datetime(2015, 9, 1))
    assert tishrei_5776.friendly == "Sunday, 5:07 pm and 9 chalakim"
    assert tishrei_5776.timestamp == datetime.datetime(
        2015, 9, 13, 14, 46, 33, 504000, tzinfo=datetime.timezone.utc
    )

    # Shevat 5788 falls on 27 Tevet (Jan 26, 2028)
    shevat_5788 = mh.get_actual_molad(datetime.datetime(2028, 1, 20))
    assert shevat_5788.friendly == "Wednesday, 9:28 pm and 0 chalakim"
    assert shevat_5788.timestamp == datetime.datetime(
        2028, 1, 26, 19, 7, 3, 504000, tzinfo=datetime.timezone.utc
    )


def test_kiddush_levana_window_lifecycle():
    tz_ny = ZoneInfo('America/New_York')
    mh = MoladHelper(Config(time_zone='America/New_York'))

    # Molad Nissan 5784: 2024-04-08T20:36:26.837333Z (16:36:26.837333 EDT)
    molad_nissan_utc = datetime.datetime(
        2024, 4, 8, 20, 36, 26, 837333, tzinfo=datetime.timezone.utc
    )
    nissan_earliest_utc = molad_nissan_utc + datetime.timedelta(hours=72)
    nissan_latest_utc = molad_nissan_utc + datetime.timedelta(
        days=14, hours=18, minutes=22, seconds=1, microseconds=666667
    )

    # Molad Iyar 5784: 2024-05-08T09:20:30.170667Z
    molad_iyar_utc = datetime.datetime(
        2024, 5, 8, 9, 20, 30, 170667, tzinfo=datetime.timezone.utc
    )
    iyar_earliest_utc = molad_iyar_utc + datetime.timedelta(hours=72)
    iyar_latest_utc = molad_iyar_utc + datetime.timedelta(
        days=14, hours=18, minutes=22, seconds=1, microseconds=666667
    )

    # Before earliest (Rosh Chodesh Nissan & 1 second before earliest)
    for dt in [
        datetime.datetime(2024, 4, 9, 12, 0, tzinfo=tz_ny),
        (nissan_earliest_utc - datetime.timedelta(seconds=1)).astimezone(tz_ny),
    ]:
        kl = mh.get_kiddush_levana(dt)
        assert kl.can_say is False
        assert kl.month == "Nissan"
        assert kl.earliest == nissan_earliest_utc
        assert kl.latest == nissan_latest_utc
        assert kl.earliest.tzinfo == tz_ny
        assert kl.latest.tzinfo == tz_ny

    # Exactly at earliest
    kl_start = mh.get_kiddush_levana(nissan_earliest_utc.astimezone(tz_ny))
    assert kl_start.can_say is True
    assert kl_start.month == "Nissan"
    assert kl_start.earliest == nissan_earliest_utc
    assert kl_start.latest == nissan_latest_utc

    # Mid-window (10 Nissan, when get_molad returns Iyar)
    mid_dt = datetime.datetime(2024, 4, 18, 22, 0, tzinfo=tz_ny)
    kl_mid = mh.get_kiddush_levana(mid_dt)
    assert kl_mid.can_say is True
    assert kl_mid.month == "Nissan"
    assert kl_mid.earliest == nissan_earliest_utc
    assert kl_mid.latest == nissan_latest_utc

    # Exactly at latest
    kl_end = mh.get_kiddush_levana(nissan_latest_utc.astimezone(tz_ny))
    assert kl_end.can_say is True
    assert kl_end.month == "Nissan"
    assert kl_end.earliest == nissan_earliest_utc
    assert kl_end.latest == nissan_latest_utc

    # 1 second after latest -> rolls over to Iyar
    after_dt = (nissan_latest_utc + datetime.timedelta(seconds=1)).astimezone(tz_ny)
    kl_after = mh.get_kiddush_levana(after_dt)
    assert kl_after.can_say is False
    assert kl_after.month == "Iyar"
    assert kl_after.earliest == iyar_earliest_utc
    assert kl_after.latest == iyar_latest_utc


def test_kiddush_levana_dst_crossover():
    # Cheshvan 5785 crosses America/New_York fall-back on 2024-11-03
    tz_ny = ZoneInfo('America/New_York')
    mh = MoladHelper(Config(time_zone='America/New_York'))

    kl = mh.get_kiddush_levana(datetime.datetime(2024, 11, 2, 12, 0, tzinfo=tz_ny))
    assert kl.month == "Cheshvan"
    # Molad Cheshvan 5785 is 2024-11-01T13:44:50.170667Z (09:44:50 EDT)
    # +72 hours exact = 2024-11-04T13:44:50.170667Z (08:44:50 EST)
    expected_earliest = datetime.datetime(
        2024, 11, 4, 8, 44, 50, 170667, tzinfo=tz_ny
    )
    assert kl.earliest == expected_earliest
    assert kl.earliest.utcoffset() == datetime.timedelta(hours=-5)
    assert kl.latest - kl.earliest == datetime.timedelta(
        days=11, hours=18, minutes=22, seconds=1, microseconds=666667
    )


def test_kiddush_levana_elul_to_tishrei_rollover():
    tz_ny = ZoneInfo('America/New_York')
    mh = MoladHelper(Config(time_zone='America/New_York'))

    # Late Elul 5784 (after Elul latest has passed, before Tishrei 5785)
    dt = datetime.datetime(2024, 9, 25, 12, 0, tzinfo=tz_ny)
    kl = mh.get_kiddush_levana(dt)
    assert kl.can_say is False
    assert kl.month == "Tishrei"
    # Molad Tishrei 5785 is 2024-10-03T01:00:46.837333Z
    expected_tishrei_molad = datetime.datetime(
        2024, 10, 3, 1, 0, 46, 837333, tzinfo=datetime.timezone.utc
    )
    assert kl.earliest == expected_tishrei_molad + datetime.timedelta(hours=72)


def test_kiddush_levana_input_types_and_consistency():
    tz_ny = ZoneInfo('America/New_York')
    mh = MoladHelper(Config(time_zone='America/New_York'))

    naive_dt = datetime.datetime(2024, 4, 15, 21, 0)
    aware_ny_dt = naive_dt.replace(tzinfo=tz_ny)
    aware_utc_dt = aware_ny_dt.astimezone(datetime.timezone.utc)
    date_only = datetime.date(2024, 4, 15)

    kl_naive = mh.get_kiddush_levana(naive_dt)
    kl_ny = mh.get_kiddush_levana(aware_ny_dt)
    kl_utc = mh.get_kiddush_levana(aware_utc_dt)
    kl_date = mh.get_kiddush_levana(date_only)

    for kl in (kl_naive, kl_ny, kl_utc, kl_date):
        assert kl.can_say is True
        assert kl.month == "Nissan"
        assert kl.earliest == kl_ny.earliest
        assert kl.latest == kl_ny.latest

    assert mh.can_say_kiddush_levana(aware_ny_dt) is True
    details = mh.get_molad(naive_dt)
    assert details.kiddush_levana.can_say == kl_naive.can_say
    assert details.kiddush_levana.earliest == kl_naive.earliest
    assert details.kiddush_levana.latest == kl_naive.latest
    assert details.kiddush_levana.month == kl_naive.month

