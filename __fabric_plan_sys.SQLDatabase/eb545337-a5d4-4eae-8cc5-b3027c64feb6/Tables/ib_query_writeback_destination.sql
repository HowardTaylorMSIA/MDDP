CREATE TABLE [eb545337-a5d4-4eae-8cc5-b3027c64feb6].[ib_query_writeback_destination] (
    [id]           INT            IDENTITY (1, 1) NOT NULL,
    [queryId]      INT            NOT NULL,
    [connectionId] VARCHAR (255)  CONSTRAINT [DF_912e32fa42ce402d03425080472] DEFAULT ('') NOT NULL,
    [tableName]    VARCHAR (255)  NOT NULL,
    [settings]     VARCHAR (MAX)  NOT NULL,
    [settingsHash] VARCHAR (255)  NULL,
    [status]       INT            CONSTRAINT [DF_8e1d9f6a0f12840702bfd80af7a] DEFAULT ((10)) NOT NULL,
    [createdBy]    NVARCHAR (128) NOT NULL,
    [updatedBy]    NVARCHAR (128) NOT NULL,
    [createdAt]    INT            NOT NULL,
    [updatedAt]    INT            NOT NULL,
    CONSTRAINT [PK_f72adf9413b4d2d62fa634c8ca7] PRIMARY KEY CLUSTERED ([id] ASC),
    CONSTRAINT [FK_7534fdf394126d74de811d59cd7] FOREIGN KEY ([queryId]) REFERENCES [eb545337-a5d4-4eae-8cc5-b3027c64feb6].[ib_queries] ([id]) ON DELETE CASCADE
);


GO

CREATE NONCLUSTERED INDEX [idx_ib_query_writeback_destination_queryId]
    ON [eb545337-a5d4-4eae-8cc5-b3027c64feb6].[ib_query_writeback_destination]([queryId] ASC);


GO

