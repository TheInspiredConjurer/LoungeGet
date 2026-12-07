export type ChangeValue={
  old: string|null;
  new: string|null;
};

type AuditLogBase={
  auditlog_id: number;
  entity_id: string|null;
  entity_type: string;
  actor: string;
  actor_email: string|null;
  created_at: string;
};

export type AuditLog=
  |(AuditLogBase&{
    action_type: 'UPDATED';
    changes: Record<string, Record<string, ChangeValue>>;
  })
  |(AuditLogBase&{
    action_type: 'CREATED'|'DELETED'; // Add your other action types here
    changes: Record<string, ChangeValue>;
  });