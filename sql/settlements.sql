-- 월결산 테이블 (Supabase SQL Editor에서 한 번 실행)
create table if not exists settlements (
  id          text primary key,
  year        int  not null,
  month       int  not null,
  text        text not null default '',
  updated_at  text not null default '',
  unique (year, month)
);
